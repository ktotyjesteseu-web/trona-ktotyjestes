# Seria powitalna po pobraniu poradnika „Pierwsze 30 dni bez alkoholu”.
# Każdy mail: dzień wysyłki (licząc od potwierdzenia zapisu), temat, podgląd, grafika, treść (akapity HTML), przycisk.
YT = "https://www.youtube.com/watch?v="
PDF = "https://ktotyjestes.eu/pliki/Pierwsze-30-dni-bez-alkoholu.pdf"
ZAPISY = "https://ktotyjestes.eu/jak-pracuje/#zapisy"

MAILE = [
 dict(dzien=0, temat="Twój poradnik i jedna rzecz na dziś",
  podglad="Nie musisz czytać wszystkiego naraz. Zacznij od jednej rzeczy.",
  grafika="mail1.jpg", alt="Na start: jedna rzecz na dziś",
  akapity=[
   "dziękuję, że pobrałeś poradnik <b>„Pierwsze 30 dni bez alkoholu”</b>. Gdyby gdzieś Ci się zapodział, jest tutaj: <a href=\"" + PDF + "\" style=\"color:#111;font-weight:bold\">pobierz poradnik (PDF)</a>.",
   "Nie musisz czytać wszystkiego naraz. Na dziś proponuję tylko jedną rzecz: <b>zacznij prowadzić dzienniczek głodu</b>, który jest na końcu poradnika. Wystarczą trzy zapiski: godzina, siła chęci picia od 0 do 10 i co się wtedy działo.",
   "Po tygodniu zobaczysz rzeczy, których nie widać „na oko”: o jakich porach, w jakich sytuacjach i po jakich emocjach chęć picia rośnie najbardziej. To najcenniejsza wiedza o sobie na początku tej drogi.",
   "Przez najbliższe dwa tygodnie wyślę Ci jeszcze cztery krótkie wiadomości. Każda o jednej rzeczy, która w pierwszym miesiącu robi największą różnicę. Potem będę pisał rzadko.",
   "<b>Jedna ważna rzecz na koniec:</b> jeśli pijesz codziennie albo w dużych ilościach, nie odstawiaj alkoholu nagle na własną rękę. Najpierw porozmawiaj z lekarzem. Zespół abstynencyjny bywa groźny.",
  ],
  przycisk=("Pobierz poradnik (PDF)", PDF), film=None),

 dict(dzien=2, temat="Głód alkoholowy to fala. Minie.",
  podglad="Co zrobić w tych kilkunastu minutach, kiedy chęć picia jest najsilniejsza.",
  grafika="mail2.jpg", alt="Głód alkoholowy: to fala, minie",
  akapity=[
   "dziś o tym, co w pierwszych tygodniach jest najtrudniejsze: o nagłej, silnej chęci napicia się.",
   "Głód alkoholowy nie świadczy o słabym charakterze. To wyuczona reakcja mózgu. Przez lata alkohol był odpowiedzią na stres, zmęczenie albo nudę, więc mózg przypomina o tym skojarzeniu.",
   "Najważniejsze, co warto wiedzieć: <b>głód działa jak fala</b>. Narasta, osiąga szczyt i opada. Jeśli nie sięgniesz po alkohol, zwykle opada w ciągu kilkunastu do 30 minut. A każda przeczekana fala osłabia następne.",
   "Kiedy przyjdzie, spróbuj tak:<br>1. Nazwij to: „To głód. To fala. Minie”.<br>2. Kilka powolnych oddechów, wydech dłuższy niż wdech.<br>3. Sprawdź, czy nie jesteś głodny, zły, samotny albo zmęczony. Zajmij się tym, czego Ci brakuje.<br>4. Zmień miejsce i zrób coś rękami.",
   "Po fali zapisz w dzienniczku, co pomogło. Z czasem zbierzesz własną listę sposobów.",
   "Jeśli wolisz posłuchać, mówię o tym w odcinku poniżej.",
  ],
  przycisk=None, film=("8yvXhHhE3lk", "Dlaczego nie mogę przestać pić? Głód alkoholowy")),

 dict(dzien=5, temat="Pułapka „skoro jest lepiej”",
  podglad="Dlaczego koniec pierwszego tygodnia bywa podstępny i co zrobić ze snem.",
  grafika="mail3.jpg", alt="Pierwsze tygodnie: sen i pułapka „jest lepiej”",
  akapity=[
   "pod koniec pierwszego tygodnia u wielu osób ostre objawy słabną. I wtedy często pojawia się myśl: <i>„skoro jest lepiej, to chyba nie mam problemu”</i>.",
   "To jedna z najczęstszych pułapek. Lepsze samopoczucie to efekt tego, że nie pijesz, a nie dowód, że picie nie było problemem. Jeśli ta myśl przyjdzie, zapisz ją w dzienniczku. Zobaczysz ją wtedy z dystansu.",
   "Druga rzecz to <b>sen</b>. W pierwszych tygodniach bywa płytki i przerywany, czasem przez kilka miesięcy. Pojawiają się też wyraziste sny, także o piciu. To naturalne i mija.",
   "Badania pokazują, że bezsenność zwiększa ryzyko powrotu do picia, więc warto o sen zadbać: stałe godziny, mniej kawy po południu, telefon odłożony przed snem. Jeśli bezsenność trwa, porozmawiaj z lekarzem. Nie ratuj się alkoholem ani lekami „od znajomych”.",
   "Więcej o tym, co dzieje się po odstawieniu alkoholu, w tym odcinku:",
  ],
  przycisk=None, film=("-q_V_2Gs8Mk", "Odstawić alkohol – i co dalej?")),

 dict(dzien=9, temat="Gdy się potkniesz",
  podglad="Jedno potknięcie nie przekreśla całej pracy. Najgroźniejsza jest myśl, która przychodzi zaraz po nim.",
  grafika="mail4.jpg", alt="Gdy się potkniesz: informacja, nie wyrok",
  akapity=[
   "ten mail piszę na wszelki wypadek. Może Ci się nie przyda, i oby.",
   "Jeśli po kilku dniach czy tygodniach się napijesz, to <b>nie przekreśla całej pracy</b>. Najgroźniejsza jest wtedy myśl: <i>„i tak już wszystko zepsułem, to mogę pić dalej”</i>. Badacze nawrotów nazywają to efektem złamanej abstynencji. To ta myśl zamienia jedno potknięcie w powrót do picia.",
   "Co wtedy zrobić:<br>1. Zatrzymaj się teraz, a nie „od poniedziałku”.<br>2. Zapisz w dzienniczku, co się wydarzyło: godzina, miejsce, ludzie, emocje, myśli.<br>3. Potraktuj to jak informację, nie wyrok. Właśnie zobaczyłeś, gdzie jest Twoje słabe miejsce.<br>4. Powiedz o tym komuś zaufanemu. Wstyd rośnie w ukryciu.",
   "Jeśli było Ci po prostu bardzo ciężko, możesz też odpisać na tego maila. Czytam odpowiedzi.",
   "A jeśli chcesz zobaczyć, jak wygląda dłuższa droga, posłuchaj odcinka o pierwszym roku bez alkoholu:",
  ],
  przycisk=None, film=("HJQ9u3gkfZI", "Pierwszy rok bez alkoholu – co się zmieni?")),

 dict(dzien=14, temat="Dwa tygodnie. Jak Ci idzie?",
  podglad="Ostatni mail z tej serii. Kilka rzeczy, które możesz zrobić dalej, jeśli zechcesz.",
  grafika="mail5.jpg", alt="Dwa tygodnie: jak Ci idzie?",
  akapity=[
   "minęły dwa tygodnie, odkąd pobrałeś poradnik. To ostatni mail z tej krótkiej serii.",
   "Chciałbym zapytać po prostu: <b>jak Ci idzie?</b> Jeśli masz ochotę, odpisz kilka słów. Nawet jedno zdanie. Czytam każdą odpowiedź.",
   "Gdybyś chciał iść dalej, masz kilka możliwości. Wszystkie są dobrowolne:",
   "• <a href=\"https://www.youtube.com/playlist?list=PLP8G-KWnPecEmXH7K7Vw4754Lr2aklFTu\" style=\"color:#111;font-weight:bold\">Playlista „Jak przestać pić – alkoholizm krok po kroku”</a>: odcinki podcastu w kolejności, która ma sens.<br>• <a href=\"https://ktotyjestes.eu/grupa-wsparcia/\" style=\"color:#111;font-weight:bold\">Grupa wsparcia online</a> dla mężczyzn w pierwszym roku trzeźwości: środy o 18:00, start 3 lutego.<br>• <b>Bezpłatna, 15-minutowa rozmowa ze mną</b>, żeby sprawdzić, czy i jak mogę Ci pomóc. Bez zobowiązań i bez oceniania.",
   "Od teraz będę pisał rzadko, tylko gdy pojawi się coś naprawdę wartego uwagi.",
  ],
  przycisk=("Umów bezpłatną rozmowę", ZAPISY), film=None),
]
