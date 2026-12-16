<?php
// Miniatura z własnego serwera (pobrana raz z YouTube i zapisana w assets/yt) – odwiedzający nie łączą się z YouTube.
function miniatura($id) {
    if (!preg_match('/^[A-Za-z0-9_-]{11}$/', $id)) return '';
    $plik = __DIR__ . '/assets/yt/' . $id . '.jpg';
    if (!is_file($plik)) {
        $ctx = stream_context_create(['http' => ['timeout' => 4]]);
        $dane = @file_get_contents('https://i.ytimg.com/vi/' . $id . '/mqdefault.jpg', false, $ctx);
        if ($dane && strlen($dane) > 1000) { @mkdir(dirname($plik), 0755, true); @file_put_contents($plik, $dane); }
    }
    return is_file($plik) ? '/assets/yt/' . $id . '.jpg' : 'https://i.ytimg.com/vi/' . $id . '/mqdefault.jpg';
}

// KTO TY JESTEŚ? – odcinki z YouTube do pasków na stronie głównej.
//   /odcinki.php?typ=nowe       – 3 najnowsze odcinki (kanał RSS, bez klucza), odświeżane co godzinę
//   /odcinki.php?typ=popularne  – 3 najczęściej oglądane (YouTube Data API, wymaga klucza w config.php), co 24 godziny
// Krótkie filmy (Shorts) są pomijane.

const CHANNEL_ID = 'UCNusieepc7t_GyHy7hBfenw';
const LIMIT      = 3;
const MIN_SECONDS = 181; // krótsze filmy traktujemy jak Shorts

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: public, max-age=900');

$typ = (isset($_GET['typ']) && $_GET['typ'] === 'popularne') ? 'popularne' : 'nowe';
$cacheFile = __DIR__ . '/cache/' . $typ . '.json';
$ttl = $typ === 'popularne' ? 86400 : 3600;

$apiKey = '';
if (is_file(__DIR__ . '/config.php')) {
    $cfg = include __DIR__ . '/config.php';
    if (is_array($cfg) && !empty($cfg['youtube_api_key'])) $apiKey = $cfg['youtube_api_key'];
}

if (is_file($cacheFile) && (time() - filemtime($cacheFile)) < $ttl) {
    readfile($cacheFile);
    exit;
}

function http_get($url) {
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_FOLLOWLOCATION => true,
            CURLOPT_TIMEOUT        => 8,
            CURLOPT_USERAGENT      => 'ktotyjestes.eu',
        ]);
        $body = curl_exec($ch);
        $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);
        return ($code >= 200 && $code < 300) ? $body : false;
    }
    return @file_get_contents($url, false, stream_context_create(['http' => ['timeout' => 8]]));
}

function iso_seconds($d) { // PT1H47M23S -> sekundy
    if (!preg_match('/PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/', $d, $m)) return 0;
    return (int)($m[1] ?? 0) * 3600 + (int)($m[2] ?? 0) * 60 + (int)($m[3] ?? 0);
}

function latest_from_rss() {
    $xml = http_get('https://www.youtube.com/feeds/videos.xml?channel_id=' . CHANNEL_ID);
    $out = [];
    if (!$xml || !($feed = @simplexml_load_string($xml))) return $out;
    foreach ($feed->entry as $entry) {
        $href = '';
        foreach ($entry->link as $l) { $href = (string) $l['href']; }
        if (strpos($href, '/shorts/') !== false) continue; // pomiń Shorts
        $yt    = $entry->children('http://www.youtube.com/xml/schemas/2015');
        $media = $entry->children('http://search.yahoo.com/mrss/');
        $id    = (string) $yt->videoId;
        if ($id === '') continue;
        $out[] = [
            'id' => $id,
            'title' => (string) $entry->title,
            'url' => 'https://www.youtube.com/watch?v=' . $id,
            'thumb' => miniatura($id),
            'published' => (string) $entry->published,
            'description' => mb_substr((string) $media->group->description, 0, 400),
        ];
        if (count($out) >= LIMIT) break;
    }
    return $out;
}

function popular_from_api($key) {
    $out = [];
    if ($key === '') return $out;
    $q = http_build_query(['part' => 'id', 'channelId' => CHANNEL_ID, 'order' => 'viewCount',
                           'type' => 'video', 'maxResults' => 15, 'key' => $key]);
    $s = json_decode((string) http_get('https://www.googleapis.com/youtube/v3/search?' . $q), true);
    if (empty($s['items'])) return $out;
    $ids = [];
    foreach ($s['items'] as $it) if (!empty($it['id']['videoId'])) $ids[] = $it['id']['videoId'];
    $q = http_build_query(['part' => 'snippet,contentDetails,statistics', 'id' => implode(',', $ids), 'key' => $key]);
    $v = json_decode((string) http_get('https://www.googleapis.com/youtube/v3/videos?' . $q), true);
    if (empty($v['items'])) return $out;
    $items = array_filter($v['items'], function ($it) {
        return iso_seconds($it['contentDetails']['duration'] ?? '') >= MIN_SECONDS;
    });
    usort($items, function ($a, $b) {
        return (int)($b['statistics']['viewCount'] ?? 0) <=> (int)($a['statistics']['viewCount'] ?? 0);
    });
    foreach (array_slice($items, 0, LIMIT) as $it) {
        $id = $it['id'];
        $out[] = [
            'id' => $id,
            'title' => $it['snippet']['title'],
            'url' => 'https://www.youtube.com/watch?v=' . $id,
            'thumb' => miniatura($id),
            'published' => $it['snippet']['publishedAt'],
            'views' => (int)($it['statistics']['viewCount'] ?? 0),
            'description' => mb_substr($it['snippet']['description'] ?? '', 0, 400),
        ];
    }
    return $out;
}

$out = $typ === 'popularne' ? popular_from_api($apiKey) : latest_from_rss();

if ($out) {
    $json = json_encode($out, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    if (!is_dir(dirname($cacheFile))) @mkdir(dirname($cacheFile), 0755, true);
    @file_put_contents($cacheFile, $json, LOCK_EX);
    echo $json;
} elseif (is_file($cacheFile)) {
    readfile($cacheFile); // YouTube nie odpowiedział – ostatnia zapisana wersja
} else {
    echo '[]'; // strona pokaże treść zapasową
}
