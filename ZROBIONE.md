# KTO TY JESTEŚ? – co już zrobione (czytaj przed każdą nową pracą)

Stan na 14 grudnia 2026. Uzupełniaj ten plik po każdej większej zmianie.
Cel całości: więcej wyświetleń i więcej klientów dla Marka (zysk, nie wygoda).

## Zasady ustalone z Markiem

- Odpowiedzi tylko po polsku, krótkie zdania, bez tabel, krok po kroku. Marek jest niedowidzący, pracuje na telefonie.
- Robić całość dobrze i dopiero wtedy raportować, nie kawałkami. Komputer (Chrome) jest włączony – używać go.
- Gdy limit YouTube API się wyczerpie albo automat czegoś nie umie, nie czekać do jutra – robić to samo w przeglądarce (YouTube Studio, konto authuser=1).
- Decydować pod wyświetlenia i zysk, nie pod wygodę.
- Nie podkreślać trzeźwości Marka. Podkreślać kompetencje: licencjat z psychologii, studia magisterskie z psychologii klinicznej.
- Słownictwo: bez „doradztwo”, „porada”, „doradca”, „konsultacja” (VAT). Używać: spotkanie, rozmowa, psychoedukacja, wsparcie. Bez „terapia”, „leczenie”, „pacjent”, „psychoterapeuta”.
- Bez dawek leków. Benzodiazepiny tylko z psychiatrą. Zawsze 112 i 116 123.
- Nic nie publikować (artykuły, posty, maile) bez wyraźnej zgody Marka.
- Shortów na YouTube domyślnie NIE ruszać.
- Tytuł filmu „Samodzielny detoks” zostaje bez zmian.
- Patronite nic nie daje – nie promować go.
- Adres gabinetu nie jest publiczny (zbór się jeszcze nie zgodził).
- Serwer OVH: ruszać tylko www i marek. Prywatnego archiwum zdjęć i filmów nie dotykać ani nie przeglądać.
- DNS: tylko dodawać rekordy, nigdy nie zmieniać istniejących. Bazy WordPress nie ruszać.
- Hasła, klucze, kody i zgody OAuth wpisuje i klika sam Marek.
- Facebook: tylko jako strona, bez płatnej promocji.

## Strona ktotyjestes.eu (to repozytorium)

- Nowa strona bez WordPressa, działa od 13.12.2026. `build.py` generuje HTML, wdrożenie automatem na OVH po każdym pushu.
- Podstrony: /alkohol/, /benzodiazepiny/, /dda/, /depresja/, /dla-bliskich/, /jak-pracuje/ (z zapisami #zapisy), /grupa-wsparcia/, /o-mnie/, /blog/, /poradnik/, /polityka-prywatnosci/.
- Bezpłatna, 15-minutowa rozmowa: https://ktotyjestes.eu/jak-pracuje/#zapisy (kalendarz Cal.com, wydarzenie „Bezpłatna rozmowa (15 min)”).
- Od 14.12.2026 w Cal.com wymagane pytanie „Skąd o mnie wiesz?”: YouTube, Google, poradnik/mail, Facebook/Instagram, polecenie, inne. Źródło każdego zapisu jest w szczegółach rezerwacji.
- Grupa wsparcia online dla mężczyzn w pierwszym roku trzeźwości: środy 18:00, start 3.02.2027, 80 zł lub 544 zł z góry.
- Blog: automat robi artykuły z odcinków (transkrypcje z YouTube). Artykuły: „Jak przestać chcieć pić”, „Święta bez alkoholu” (15.12.2026, post FB 15.12 19:30). Film w artykule wyświetla się jako miniatura z linkiem do YouTube.
- 15.12.2026 wtorkowe zadania (artykuł, przypinanie) nie ruszyły – skończył się limit użycia konta. Zrobione ręcznie. Przy braku limitu sprawdzać w wtorki, czy zadania przeszły.
- Google: profil firmy założony, czeka na akceptację Google. Search Console zweryfikowane.
- Mierzenie zapisów z YouTube: dopiero po kilku tygodniach działania strony (pierwszy przegląd 14.01.2027).

## Poradnik i lista mailowa (Brevo)

- Poradnik PDF „Pierwsze 30 dni bez alkoholu” z dzienniczkiem głodu: /pliki/Pierwsze-30-dni-bez-alkoholu.pdf, zapis na /poradnik/.
- Brevo: lista #4 „Poradnik – Pierwsze 30 dni”, potwierdzenie zapisu (double opt-in, szablon #1), nadawca noreply@ktotyjestes.eu, odpowiedzi na kontakt@ktotyjestes.eu.
- Seria powitalna (5 maili z grafikami, nienachalna) – AKTYWNA od 14.12.2026, automatyzacja „Seria powitalna – poradnik 30 dni”:
  dzień 0, 2, 5, 9, 14. Szablony Brevo #2–#6. Źródła: `maile/`, grafiki `www/grafiki/maile/`.
  Zmiana treści: edytuj `maile/tresci.py`, uruchom `python3 maile/zbuduj.py`, potem workflow `brevo.yml`.
- Do 14.12 nikt jeszcze nie pobrał poradnika (strona od 13.12).

## YouTube (kanał @ktotyjesteseu)

- Miniatury: 22 nowe (styl strony, czcionka Anton, logo, zdjęcia tematyczne z Unsplash, nie kadry Marka). Kopie starych: /home/claude/stare-miniatury (9 starych nie ma kopii).
- Ekrany końcowe z linkiem do strony (poradnik albo zapisy) na 23 długich filmach. Patronite podmieniony na zapisy (Kramarz, Kozioł).
- Karty z linkiem na 5 filmach.
- Reklamy w trakcie wyłączone w relaksacjach (przed i po zostają).
- Wszystkie długie filmy: opis z linkiem do rozmowy na górze, 112/116 123 na dole, przypięty komentarz z zaproszeniem. Stan w `yt_linki.json`.
- Testy A/B tytułów: -q_V_2Gs8Mk i T5L1AtYrNKc (opisy i komentarze dla nich po 16.01.2027).
- Odcinek z Kramarzem (Easyway): usunięty link do Easyway i produkty z Zakupów. Współpraca (kanał Easyway jako współtwórca) zostaje – przychód i wyświetlenia są Marka. Marek sam negocjuje z Easyway afiliację (kod rabatowy, lista sprzedaży, ewentualnie stała opłata).
- Baner nowy (styl strony, wschód słońca), opis kanału nowy, pierwszy link = zapisy.
- Strona główna kanału: zwiastun „Pierwszy rok bez alkoholu”, Tematy (8 playlist), Popularne, Jak przestać pić, Benzodiazepiny, Filmy, Posty, Współpraca.
- Playlisty: 9 publicznych z opisami i sortowaniem „najpopularniejsze”. Nowa „Benzodiazepiny – jak bezpiecznie odstawić”. Stare (Psychologia, Motywacja, Uzależnienia, Zagrożenia technologiczne, Wywiady, arcyKSIĄŻKI) ustawione jako prywatne, nie skasowane.
- Komentarze: 14.12.2026 YouTube Studio nie pokazywał żadnych komentarzy bez odpowiedzi na całym kanale – Marek odpowiada na bieżąco. Narzędzie `youtube-komentarze.yml` (tryb pobierz/odpowiedz) pobiera wątki bez odpowiedzi kanału przez API i wysyła zatwierdzone odpowiedzi.
- Kopia bazowego CTR sprzed zmian: /home/claude/min20/ctr_przed.json.

## Social media

- Facebook (strona „Kto ty jesteś?”): przycisk „Zarejestruj się” prowadzi do zapisów, w opisie „Bezpłatna rozmowa: ktotyjestes.eu”. W opisie jest „trzeźwy od 2020 roku” – do decyzji Marka, czy zmienić na kompetencje.
- Instagram @ktotyjesteseu: nowy biogram (14.12.2026) z „👇 Bezpłatna rozmowa”. Link w biogramie da się zmienić tylko w aplikacji na telefonie – Marek ma ustawić https://ktotyjestes.eu/jak-pracuje/#zapisy jako pierwszy link. W Chrome Instagram jest domyślnie na koncie realisud_com (praca Marka) – po zmianach przełączać z powrotem.

- Buffer: automat publikuje zaakceptowane posty (`posty_social.json`), np. posty świąteczne 17–20.12.

## Automaty (GitHub Actions w tym repozytorium)

- `wdrozenie.yml` – strona na OVH (push i codziennie rano).
- `youtube-opisy.yml` – opisy i komentarze pod nowymi długimi filmami (pomija Shorty i filmy z testem A/B), codziennie po 9:05.
- `transkrypcje.yml` – transkrypcje odcinków (14.12 zakończył się błędem – do sprawdzenia).
- `buffer.yml` – posty społecznościowe.
- `brevo.yml` – ustawienia Brevo i szablony serii powitalnej.
- Limit YouTube API: 10 tys. jednostek dziennie, odnawia się o 9:00.

## Zaplanowane zadania

- Wtorki 10:13 – przypinanie komentarzy pod nowymi filmami.
- Wtorki 9:37 – szkic artykułu do poradnika (do akceptacji Marka).
- 14.01.2027 10:00 – wyniki testów A/B, CTR miniatur vs ctr_przed.json, pierwsze dane zapisów ze strony.

## Następne kroki

- Gotowe 15.12.2026 (w `plany/`): scenariusz odcinka „Sylwester bez alkoholu” (Marek nagrywa w tym tygodniu, publikacja do 27–28.12), 13 klipów na Reels/TikTok z 4 odcinków, plan 5 odcinków o benzodiazepinach. Transkrypcje top filmów pobrane (workflow transkrypcje ma wejście „pierwsze”).

- Marek nagrywa w tym tygodniu odcinek noworoczny. Potem: delirium tremens, acodin. Przy każdym: tytuł pod wyszukiwanie, miniatura w stylu kanału, opis i komentarz z zapisami, artykuł na bloga.
- Sprawdzić błąd workflow transkrypcji.
- Z planu rozwoju (plan.md) zostaje po stronie Marka: JDG, superwizja, OC, kontrakt z klientem, nowy cennik, sieć lekarzy w Szczecinie, ZnanyLekarz po obronie.

## Rolki (15.12.2026)
- Droga: Marek wrzuca odcinek na Dysk ktotyjestes.eu (główny folder), ja ustawiam „Każda osoba mająca link” (za jego zgodą), potem workflow rolki.yml (inputs: drive_id, film, tylko). Klipy definiuje rolki/klipy.json (frazy od/do). faster-whisper medium daje czasy słów, ffmpeg robi 9:16 z napisami, haczykiem i planszą końcową. Wynik to artefakt „rolki”.
- HJQ9u3gkfZI: Drive id 1-UdsQl7T-mxm3TuwbBAwvQadOa5wVu73. Rolki 1–4 zrobione i wysłane Markowi do akceptacji. Opisy w rolki/Opisy-rolek-1-4.txt.
- Po akceptacji: wrzucić mp4 do www/rolki (OVH), dodać obsługę wideo w buffer.py (Reels na IG), sprawdzić, czy TikTok jest w Buffer. Potem wyłączyć udostępnianie pliku na Dysku.
- YouTube Studio „Pobierz” zapisuje plik tylko na komputer Marka. Takeout się nie nadaje (Dysk 11/15 GB, eksportuje cały kanał).
- 15.12: rolki 1–4 w www/rolki (OVH) i w posty_social.json (osobne wpisy -fb i -ig, pole "wideo", typ reel). 16.12 i 18.12 już są w Bufferze, 27.12 i 29.12 wejdą same (okno 12 dni). TikTok nie jest podłączony w Bufferze (są tylko FB i IG). Udostępnianie pliku na Dysku wyłączone.
- 15.12 wieczorem: TikTok @ktotyjestes.eu podłączony do Buffera (logowanie kodem QR zeskanowanym przez Marka). Wpisy -tt w posty_social.json. Realbud w Chrome jest wylogowany na TikToku i Marek loguje się sam.
- 15.12 noc: rolki świąteczne 11–13 (www/rolki/swieta-*.mp4) zaplanowane na FB, IG i TikToku (21.12, 23.12, 31.12 12:00). Filmy biorę z folderu Pobrane Marka przez połączenie z komputerem (device_stage_files), transkrypcja tylko okien (narzedzia/rolki/okna.py) lokalnie. Zostały klipy 5–10 (-q_V_2Gs8Mk, 0YNHFV71H8E).
