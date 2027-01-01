from plan import *
R_=[(0,"„Nie mam problemu, miesiąc nie piłem”"),(60.0,"Kim jestem i jedna ważna zasada"),(88.7,"Gdzie jest ta pułapka"),(123.9,"„Zacznijmy od poniedziałku”"),(181.7,"Andrzej i jego 30 dni"),(252.5,"Co mówią badania o suchym styczniu"),(312.9,"Trzy pytania, które mówią więcej niż liczba dni"),(404.1,"Dlaczego zaciskanie zębów nie działa na dłużej"),(468.3,"Dla bliskich: „Przecież miesiąc nie piłem”"),(522.4,"Cztery rzeczy, które możesz zacząć dziś"),(588.1,"Co zrobić 31. dnia"),(663.1,"A jeśli już wypiłeś?"),(710.2,"Policz swoje poniedziałki"),(733.3,"Mój poniedziałek"),(830,"Jak możemy porozmawiać")]
for p in (830,): print([x for x in WD if 822<x[0]<880])
L=[]
for t,x in R_: q=int(m(t)); L.append(f"{q//60}:{q%60:02d} {x}")
d=f"""👉 Bezpłatna, 15-minutowa rozmowa ze mną: https://ktotyjestes.eu/zapisy

30 dni bez alkoholu: dlaczego suchy styczeń może być pułapką i co zrobić 31. dnia? Mówię o „od poniedziałku nie piję”, o trzech pytaniach, które mówią więcej niż liczba dni, i o czterech rzeczach, które możesz zacząć dziś. Na końcu opowiadam o jednym poniedziałku. Moim.

⚠️ Jeśli pijesz codziennie i dużo, nie odstawiaj alkoholu nagle ani sam. Zacznij od lekarza. Drgawki, majaczenie, utrata przytomności: dzwoń 112.

Rozdziały:
{chr(10).join(L)}

▶ Jak przestać CHCIEĆ pić: https://youtu.be/AsCLTkM6bQg
👥 Grupa online dla mężczyzn, którzy nie piją od co najmniej 30 dni, start 3 lutego: https://ktotyjestes.eu/grupa-wsparcia/
📘 Przewodnik dla bliskich „Pije i nie chce się leczyć”: https://ktotyjestes.eu/pije-i-nie-chce-sie-leczyc/
🎧 Podcast na Spotify: https://open.spotify.com/show/6BpLZTTZBNxmoYYwVRCvNo

Źródła:
• de Visser 2016, suchy styczeń i picie pół roku później: https://doi.org/10.1037/hea0000297
• Oscarsson 2020, postanowienia „do czegoś” i „od czegoś”: https://doi.org/10.1371/journal.pone.0234097
• Norcross 1988, dwa lata z postanowieniami: https://doi.org/10.1016/s0899-3289(88)80016-6

Andrzej z filmu jest postacią wymyśloną. Nie jestem lekarzem. Ten film to moje doświadczenie i wiedza ogólna, nie porada medyczna.
Jeśli jesteś w kryzysie, zadzwoń na telefon zaufania dla dorosłych 116 123, a przy zagrożeniu życia pod 112.
Więcej: https://ktotyjestes.eu

#alkohol #suchystyczeń #niepiję
"""
open('opis.txt','w').write(d)
tg="30 dni bez alkoholu,suchy styczeń,miesiąc bez alkoholu,jak przestać pić,jak przestać pić alkohol,od poniedziałku nie piję,postanowienia noworoczne alkohol,co daje miesiąc bez alkoholu,dry january po polsku,czy jestem alkoholikiem,uzależnienie od alkoholu,efekty niepicia alkoholu,nawrót alkoholowy,mąż pije,jak nie wrócić do picia,trzeźwość,życie bez alkoholu,Marek Środziński,Kto ty jesteś"
open('tagi.txt','w').write(tg); print(len(tg)); print('\n'.join(L))
