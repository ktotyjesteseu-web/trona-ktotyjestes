<?php
// KTO TY JESTEŚ? – przedsprzedaż przewodnika „Pije i nie chce się leczyć” (Brevo, double opt-in, osobna lista, bez płatności).
// Formularz: /pije-i-nie-chce-sie-leczyc/  →  POST tutaj  →  mail z potwierdzeniem  →  /pije-i-nie-chce-sie-leczyc/dziekuje/.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function wynik($ok, $msg, $code = 200) { http_response_code($code); echo json_encode(['ok' => $ok, 'msg' => $msg], JSON_UNESCAPED_UNICODE); exit; }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') wynik(false, 'Nieprawidłowe żądanie.', 405);

$cfg = is_file(__DIR__ . '/config.php') ? include __DIR__ . '/config.php' : [];
$key = $cfg['brevo_api_key'] ?? '';
$list = (int)($cfg['przed_list_id'] ?? 0);
$tpl = (int)($cfg['przed_template_id'] ?? 0);
if (!$key || !$list || !$tpl) wynik(false, 'Zapisy chwilowo nie działają. Napisz na kontakt@ktotyjestes.eu.', 503);

$email = trim($_POST['email'] ?? '');
$imie = trim(mb_substr(strip_tags($_POST['imie'] ?? ''), 0, 40));
$zgoda = ($_POST['zgoda'] ?? '') === 'tak';
if (!empty($_POST['strona'])) wynik(true, 'Dziękuję!');                 // pułapka na boty (ukryte pole)
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) wynik(false, 'Wpisz poprawny adres e-mail.', 422);
if (!$zgoda) wynik(false, 'Zaznacz zgodę, żebym mógł napisać do Ciebie w dniu premiery.', 422);

// prosty limit: najwyżej 5 zapisów na godzinę z jednego adresu IP
$dir = __DIR__ . '/cache';
if (!is_dir($dir)) @mkdir($dir, 0755);
$plik = $dir . '/przed_' . md5($_SERVER['REMOTE_ADDR'] ?? '') . '.txt';
$czasy = array_filter(explode(',', @file_get_contents($plik) ?: ''), fn($t) => $t && $t > time() - 3600);
if (count($czasy) >= 5) wynik(false, 'Zbyt wiele prób. Spróbuj za godzinę.', 429);
$czasy[] = time();
@file_put_contents($plik, implode(',', $czasy));
// limit na adres e-mail: 1 mail potwierdzający na 24 h
$pe = $dir . '/przedmail_' . md5(strtolower($email)) . '.txt';
if (is_file($pe) && filemtime($pe) > time() - 86400) wynik(true, 'Mail z linkiem potwierdzającym już wysłałem. Sprawdź skrzynkę, także folder Spam.');
@touch($pe);
// limit całego formularza: najwyżej 40 zapisów na godzinę (ochrona przed masową wysyłką)
$pg = $dir . '/zapisy_wszystkie.txt';
$wsz = array_filter(explode(',', @file_get_contents($pg) ?: ''), fn($t) => $t && $t > time() - 3600);
if (count($wsz) >= 40) wynik(false, 'Chwilowo zbyt wiele zapisów. Spróbuj za godzinę.', 429);
$wsz[] = time();
@file_put_contents($pg, implode(',', $wsz));

$dane = [
  'email' => $email,
  'includeListIds' => [$list],
  'templateId' => $tpl,
  'redirectionUrl' => 'https://ktotyjestes.eu/pije-i-nie-chce-sie-leczyc/dziekuje/',
];
if ($imie !== '') $dane['attributes'] = ['FIRSTNAME' => $imie];

$ch = curl_init('https://api.brevo.com/v3/contacts/doubleOptinConfirmation');
curl_setopt_array($ch, [
  CURLOPT_RETURNTRANSFER => true, CURLOPT_POST => true, CURLOPT_TIMEOUT => 10,
  CURLOPT_HTTPHEADER => ['api-key: ' . $key, 'Content-Type: application/json', 'Accept: application/json'],
  CURLOPT_POSTFIELDS => json_encode($dane),
]);
$odp = curl_exec($ch);
$kod = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

if ($kod >= 200 && $kod < 300) wynik(true, 'Sprawdź skrzynkę e-mail i kliknij link potwierdzający. 29 grudnia wyślę Ci link do zakupu.');
$blad = json_decode($odp ?: '{}', true);
if (($blad['code'] ?? '') === 'duplicate_parameter') wynik(true, 'Ten adres jest już zapisany. Sprawdź skrzynkę albo napisz na kontakt@ktotyjestes.eu.');
error_log('Brevo zapis: ' . $kod . ' ' . substr((string)$odp, 0, 300));
wynik(false, 'Coś poszło nie tak. Spróbuj ponownie za chwilę albo napisz na kontakt@ktotyjestes.eu.', 502);
