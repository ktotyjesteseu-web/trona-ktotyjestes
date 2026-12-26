<?php
// KTO TY JESTEŚ? – własny licznik odwiedzin. Bez ciasteczek, bez adresów IP, bez identyfikatorów.
// Zapisuje tylko zbiorcze liczby na dzień: wejścia wg źródła i odsłony wg strony.
// Dane w cache/ (niedostępne z sieci – reguła w .htaccess). Odczyt: workflow statystyki.yml przez SFTP.
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: no-store');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit; }
$ua = $_SERVER['HTTP_USER_AGENT'] ?? '';
if ($ua === '' || preg_match('/bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternalhit|curl|python|wget|monitor/i', $ua)) { http_response_code(204); exit; }
$p = substr(preg_replace('~[^a-z0-9/._-]~i', '', $_POST['p'] ?? '/'), 0, 200) ?: '/';
// Strony techniczne (wyłączanie urządzeń Marka, testy) nie są wizytami.
if (preg_match('~^/(nie-licz-mnie|test-sprawdzenie)~', $p)) { http_response_code(204); exit; }
$h = strtolower(substr(preg_replace('~[^a-z0-9.-]~i', '', $_POST['h'] ?? ''), 0, 100));
$z = strtolower(substr(preg_replace('~[^a-z0-9_-]~i', '', $_POST['z'] ?? ''), 0, 20));
$n = ($_POST['n'] ?? '0') === '1';

function zrodlo($h, $z) {
    $mapZ = ['yt' => 'YouTube', 'youtube' => 'YouTube', 'fb' => 'Facebook', 'facebook' => 'Facebook', 'ig' => 'Instagram',
             'instagram' => 'Instagram', 'tt' => 'TikTok', 'tiktok' => 'TikTok', 'mail' => 'E-mail', 'email' => 'E-mail',
             'gbp' => 'Profil Google (mapy)', 'qr' => 'Kod QR', 'naffy' => 'Naffy', 'gbooks' => 'Google Books'];
    if ($z !== '' && isset($mapZ[$z])) return $mapZ[$z];
    if ($h === '') return 'Bezpośrednio (wpisany adres, zakładka lub aplikacja)';
    $reguly = ['~(^|\.)google\.~' => 'Google', '~(^|\.)bing\.com$~' => 'Bing', '~duckduckgo~' => 'DuckDuckGo',
               '~(^|\.)(youtube\.com|youtu\.be)$~' => 'YouTube', '~(^|\.)(facebook\.com|fb\.com|fb\.me)$~' => 'Facebook',
               '~(^|\.)instagram\.com$~' => 'Instagram', '~tiktok~' => 'TikTok', '~(chatgpt|openai)\.com$~' => 'ChatGPT',
               '~perplexity~' => 'Perplexity', '~(claude\.ai)$~' => 'Claude', '~(sendibt|brevo|sendinblue|mail\.|poczta|gmail)~' => 'E-mail',
               '~(^|\.)(wp\.pl|onet\.pl|o2\.pl|interia\.pl)$~' => 'Portale (WP, Onet, Interia)', '~(^|\.)yahoo\.~' => 'Yahoo',
               '~(^|\.)(t\.co|x\.com|twitter\.com)$~' => 'X (Twitter)', '~linkedin~' => 'LinkedIn', '~stado\.team~' => 'stado.team'];
    foreach ($reguly as $re => $nazwa) if (preg_match($re, $h)) return $nazwa;
    return 'Inne: ' . $h;
}

$dir = __DIR__ . '/cache';
if (!is_dir($dir)) @mkdir($dir, 0750, true);
$plik = $dir . '/statystyki-' . date('Y-m') . '.json';
$dzien = date('Y-m-d');
$fp = fopen($plik, 'c+');
if (!$fp) { http_response_code(204); exit; }
flock($fp, LOCK_EX);
$dane = json_decode(stream_get_contents($fp) ?: '{}', true) ?: [];
$dane[$dzien] = $dane[$dzien] ?? ['wejscia' => [], 'odslony' => []];
$dane[$dzien]['odslony'][$p] = ($dane[$dzien]['odslony'][$p] ?? 0) + 1;
if ($n) { $zr = zrodlo($h, $z); $dane[$dzien]['wejscia'][$zr] = ($dane[$dzien]['wejscia'][$zr] ?? 0) + 1; }
ftruncate($fp, 0); rewind($fp);
fwrite($fp, json_encode($dane, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
flock($fp, LOCK_UN); fclose($fp);
http_response_code(204);
