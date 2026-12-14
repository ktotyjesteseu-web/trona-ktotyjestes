# Strona ktotyjestes.eu

Lekka strona podcastu KTO TY JESTEŚ? (Marek Środziński). Bez WordPressa.

- `build.py` – treść wszystkich podstron; generuje gotowy HTML do folderu `www/`.
- `blog_posts.json` – artykuły z bloga.
- `www/` – pliki stałe: style, skrypty, `odcinki.php` (pobiera odcinki z YouTube), `.htaccess`.
- `zrodla/` – logo (`logo.png`) i zdjęcie (`zdjecie.jpg`); automat robi z nich wszystkie rozmiary.
- `.github/workflows/wdrozenie.yml` – po każdej zmianie i codziennie rano buduje stronę i wysyła ją na OVH.

Dane FTP są tylko w sekretach repozytorium (Settings → Secrets and variables → Actions):
`FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`, opcjonalnie `YT_API_KEY`.

Co już zrobiono i ustalenia z Markiem: zobacz `ZROBIONE.md` (czytaj przed każdą nową pracą).
