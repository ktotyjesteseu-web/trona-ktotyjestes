from plan import *
R_=[(0,"„Jak długo jeszcze to piekło będzie trwać?”"),(25.6,"Kim jestem i jedna ważna zasada"),(56.0,"Ile to trwa u większości ludzi"),(135.8,"Pierwszy tydzień i okres półtrwania"),(202.5,"Mój pierwszy dzień bez tabletki"),(261.9,"Kiedy wraca głowa: pamięć i słowa"),(312.9,"Co mówią badania: skupienie i sen"),(371.8,"Dzień, w którym się złamałem"),(451.4,"70 na 100. Dlaczego ludzie wracają"),(512.9,"Jak zamknąć te trzy drzwi"),(538.6,"Życie bez tabletki i lęk"),(588.9,"Ćwiczenie: co już do Ciebie wróciło?"),(631.8,"„Biorę od 30 lat”. Słowo do bliskich"),(674.2,"Jak możemy porozmawiać"),(709.7,"Kiedy myślę: jest normalnie")]
L=[]
for t,x in R_: q=int(m(t)); L.append(f"{q//60}:{q%60:02d} {x}")
d=f"""👉 Bezpłatna, 15-minutowa rozmowa ze mną: https://ktotyjestes.eu/zapisy
❤️ Wesprzyj podcast już od 5 zł miesięcznie: https://patronite.pl/ktotyjestes

Ile trwa odstawianie benzodiazepin? Mówię wprost, ile to trwa u większości ludzi, dlaczego gorszy dzień może przyjść dopiero po kilku dniach i kiedy mnie wróciła pamięć, a kiedy słowa. Opowiadam też o dniu, w którym się złamałem i wziąłem tabletkę Xanaxu.

⚠️ Nie odstawiaj tych leków nagle ani sam. Dawkę zmniejsza się powoli, z lekarzem. Drgawki, utrata przytomności, majaczenie: dzwoń 112.

Rozdziały:
{chr(10).join(L)}

▶ Co mi pomogło rzucić benzodiazepiny: https://youtu.be/J4l-YFJLg5Y
▶ Odstawiasz i myślisz, że wariujesz? To ma nazwę: https://youtu.be/83MkmobFCEA
🎧 Podcast na Spotify: https://open.spotify.com/show/6BpLZTTZBNxmoYYwVRCvNo

Źródła:
• Prof. Heather Ashton o objawach przedłużonych: https://benzo.org.uk/pws04.htm
• Rickels 1999, sprawność po odstawieniu: https://doi.org/10.1097/00004714-199904000-00003
• Morin 2004, bezsenność i odstawianie: https://doi.org/10.1176/appi.ajp.161.2.332
• Vicens 2016, 36 miesięcy po odstawieniu: https://doi.org/10.3399/bjgp16X683485
• Rickels 1991, trzy lata po programie: https://doi.org/10.1176/ajp.148.6.757

Nie jestem lekarzem. Ten film to moje doświadczenie i wiedza ogólna, nie porada medyczna.
Jeśli jesteś w kryzysie, zadzwoń na telefon zaufania dla dorosłych 116 123, a przy zagrożeniu życia pod 112.
Więcej: https://ktotyjestes.eu

#benzodiazepiny #odstawienie #xanax
"""
open('opis.txt','w').write(d)
tg="odstawienie benzodiazepin,ile trwa odstawienie benzodiazepin,objawy odstawienia benzodiazepin,benzodiazepiny,benzodiazepiny uzależnienie,klonazepam odstawienie,xanax odstawienie,relanium odstawienie,okres półtrwania leku,zespół odstawienny,życie po benzodiazepinach,bezsenność po odstawieniu,pamięć po benzodiazepinach,nawrót,lęk po odstawieniu,alprazolam,clonazepam,Marek Środziński,Kto ty jesteś"
open('tagi.txt','w').write(tg); print(len(tg)); print('\n'.join(L))
