from plan import *
R_=[(0,"Druga w nocy, klucz w zamku"),(223.0,"Kim jestem i kiedy od razu dzwonić 112"),(255.2,"Za co Twój syn kupuje alkohol?"),(285.1,"Krystyna i jej syn Tomek"),(353.0,"Jak to wygląda od strony tego, który pije"),(394.1,"Dorosły syn mieszka z rodzicami: zasady, nie adres"),(424.7,"Pomagasz jemu czy jego piciu? Jedno pytanie"),(485.6,"Badanie: co naprawdę działa w domu"),(571.6,"Krok 1: ani złotówki do ręki"),(617.8,"Krok 2: rozmowa tylko na trzeźwo"),(661.7,"Krok 3: jedna zasada"),(710.8,"Krok 4: zaproszenie do poradni"),(766.9,"Gdy boisz się własnego syna"),(836.5,"Jedna rzecz tylko dla Ciebie"),(874.3,"Jak możesz wesprzeć kanał"),(913.6,"Przewodnik i bezpłatna rozmowa"),(939.6,"Co wie ten, kto pije")]
L=[]
for t,x in R_: q=int(m(w(t)) if t else 0); L.append(f"{q//60}:{q%60:02d} {x}")
d=f"""👉 Bezpłatna, 15-minutowa rozmowa ze mną: https://ktotyjestes.eu/zapisy
📘 Przewodnik dla rodzin „Pije i nie chce się leczyć”: https://ktotyjestes.eu/pije-i-nie-chce-sie-leczyc/
❤️ Wesprzyj kanał: https://www.youtube.com/channel/UCNusieepc7t_GyHy7hBfenw/join

Dorosły syn pije, mieszka z Tobą i Cię nie szanuje? Mówię, jak pomóc alkoholikowi, który nie chce się leczyć, kiedy to Twoje własne dziecko. Jak sprawdzić, czy pomagasz jemu, czy jego piciu. Co powiedzieć, gdy prosi o pieniądze. I co zrobić, gdy się go boisz. Cztery kroki i gotowe zdania. Mówię to jako ten, który kiedyś sam pił.

⚠️ Jeśli syn Cię bije, popycha albo Ci grozi, dzwoń 112. Niebieska Linia: 800 120 002, bezpłatna.
⚠️ Jeśli syn pije dużo i codziennie, nie zmuszaj go, żeby przestał z dnia na dzień. Zacznijcie od lekarza. Drgawki, majaczenie: 112.

Rozdziały:
{chr(10).join(L)}

▶ Krótki test „Czy jestem alkoholikiem?”: https://youtu.be/T5L1AtYrNKc
▶ Współuzależnienie, w nietrzeźwym domu: https://youtu.be/7dTnIV9nr0c
🎧 Podcast na Spotify: https://open.spotify.com/show/6BpLZTTZBNxmoYYwVRCvNo

Źródła:
• Miller, Meyers, Tonigan 1999, 130 rodzin: https://doi.org/10.1037/0022-006X.67.5.688
• Eurostat 2025, osoby 25–34 lata mieszkające z rodzicami
• Nakaz opuszczenia mieszkania na 14 dni: https://www.gov.pl/web/sprawiedliwosc/natychmiastowa-ochrona-przed-przemoca2

Krystyna i Tomek są postaciami wymyślonymi. Nie jestem lekarzem ani prawnikiem. Ten film to moje doświadczenie i wiedza ogólna, nie porada medyczna ani prawna.
Jeśli jesteś w kryzysie, zadzwoń na telefon zaufania dla dorosłych 116 123, a przy zagrożeniu życia pod 112.
Więcej: https://ktotyjestes.eu

#alkoholizm #rodzina #współuzależnienie
"""
open('opis.txt','w').write(d)
tg="dorosły syn pije,syn alkoholik,syn pije alkohol,dorosły syn mieszka z rodzicami,jak pomóc alkoholikowi,jak pomóc alkoholikowi który nie chce się leczyć,dorosłe dzieci nie szanują rodziców,brak szacunku dorosłych dzieci,dorosłe dziecko alkoholik,agresywny syn po alkoholu,współuzależnienie,alkoholizm w rodzinie,jak rozmawiać z alkoholikiem,stawianie granic alkoholikowi,Marek Środziński,Kto ty jesteś"
open('tagi.txt','w').write(tg); print(len(tg),len(d)); print('\n'.join(L))
