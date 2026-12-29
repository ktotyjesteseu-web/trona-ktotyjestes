import json,numpy as np
from sc import GL,TXT,RED,MUT
F=25; r=np.load('rms.npy'); on=r>-42; n=len(r)
WD=[(a,b,w.strip()) for s in json.load(open('tr.json')) for a,b,w in s['w']]
CIS=[];i=0
while i<n:
    if not on[i]:
        j=i
        while j<n and not on[j]: j+=1
        if j-i>=45: CIS.append((i/100,j/100))
        i=j
    else: i+=1
def w(pre,near):
    """poczatek slowa najblizej 'near'; jesli wypada w ciszy - koniec ciszy"""
    c=[a for a,b,x in WD if x.lower().startswith(pre.lower())]; assert c,pre
    t=min(c,key=lambda a:abs(a-near)); assert abs(t-near)<3,(pre,near,t)
    for a,b in CIS:
        if a-.05<=t<b: t=b
    return t
# ---- ciecia
WYT=[(164.76,171.86)]; ZOST=[(671.7,675.3)]; TEMAT=[69.4,108.4,264.9,288.5,337.9,360.7,401.6,494.3,539.8,580.2,676.9,732.5,760.0,780.1,834.2]
cuts=[(0,.44)]+list(WYT)
for a,b in CIS:
    if any(a<q and b>p for p,q in WYT+ZOST) or a<.5: continue
    pw=[x for x in WD if x[1]<=a+.45 and x[0]<a]; kon=bool(pw) and pw[-1][2][-1] in '.?!'
    cel=.95 if any(abs(b-t)<.6 for t in TEMAT) else .62 if kon else .42
    d=b-a
    if d>cel+.18: L=cel*.45; cuts.append((a+L,b-(cel-L)))
cuts=sorted((round(a*F)/F,round(b*F)/F) for a,b in cuts); KON=860.4
keep=[];t=0
for a,b in cuts:
    if a>t: keep.append((t,a))
    t=max(t,b)
keep.append((t,KON))
HOOK=w('Jeśli',21.5)-.25; HOOK=round(HOOK*F)/F   # po tym miejscu plansza tytulowa
INTRO,OUTRO=4.0,12.0
k2=[]
for a,b in keep:
    if a<HOOK<b: k2+=[(a,HOOK),(HOOK,b)]
    else: k2.append((a,b))
keep=k2; SEG=[];o=0.
for a,b in keep:
    if abs(a-HOOK)<.001 or (a>HOOK and SEG and SEG[-1][1]<HOOK): 
        if not any(s[3] for s in SEG): TI=o; o+=INTRO
    SEG.append((a,b,o,a>=HOOK-.001)); o=round((o+b-a)*F)/F
KONIEC=o; DUR=o+OUTRO
def m(t):
    """czas zrodla -> czas filmu"""
    for a,b,q,_ in SEG:
        if t<a: return q
        if t<=b: return q+t-a
    return KONIEC
# ujecia: zmiana na cieciu, nie czesciej niz co 4,5 s
UJ=[];k='M';last=-9
for i,(a,b,q,_) in enumerate(SEG):
    prz=a-SEG[i-1][1] if i else 9
    if prz>.1 and q-last>=4.5 or i==0: k='B' if k=='M' and i else 'M'; last=q; UJ.append((q,k))
def uj(t):
    j=max(i for i,(q,_) in enumerate(UJ) if q<=t+1e-6); q,k=UJ[j]; e=UJ[j+1][0] if j+1<len(UJ) else KONIEC; return k,1+.0045*min(t-q,14)
# ---- wstawki (czasy zrodla)
S=[] # (typ, od, do, dane)
def sc(nm,a,b,*c): S.append(('s',m(a),m(b),nm,[m(x)-m(a) for x in c]))
def pa(a,b,*L,kol=GL): S.append(('p',m(a),m(b),[(m(t)-m(a),x,sz,co,od) for t,x,sz,co,od in L],kol))
def ps(a,b,x,y): S.append(('b',m(a),m(b),x,y))
sc('spacer',w('zwykły',5.5)-.15,w('jakby',11.6)+3.3,w('iść',9),w('oddychać',10.4))
sc('tygodnie',w('W',31.3),40.3,w('dwóch',34.4)-.1,w('a ty' if 0 else 'ile',36.4)-.3)
pa(w('Dlaczego',50.6)-.3,63.0,(w('Dlaczego',50.6)-.1,"DLACZEGO PODŁOGA FALUJE?",92,TXT,150),(w('Dlaczego',54),"DLACZEGO WRACAJĄ ŁZY?",92,TXT,150),(w('skąd',57.2),"LĘK CZY ODSTAWIENIE?",92,GL,120))
pa(w('nie',86.3)-.2,100.95,(w('nie',86.3),"NIGDY NAGLE",150,RED,170),(w('Nagłe',93),"~nagłe odstawienie może wywołać drgawki",44,TXT,110),(w('powoli',99.6)-.2,"POWOLI I Z LEKARZEM",96,GL,110),kol=RED)
pa(w('Jeśli',101.2)-.1,108.2,(w('drgawki',102)-.2,"DRGAWKI",84,TXT,108),(w('traci',103),"UTRATA PRZYTOMNOŚCI",84,TXT,108),(w('majaczy',104.1),"MAJACZENIE",84,TXT,130),(w('dzwoń',105.5)-.2,"DZWOŃ 112",150,RED,150),kol=RED)
ps(w('Zacznę',109.5),114.6,"1. SKĄD TE DZIWNE OBJAWY?","to ma nazwę i ma przyczynę")
pa(w('nagle',121)-.4,139.8,(w('światło',121.5),"OSTRE ŚWIATŁO",82,TXT,108),(w('talerz',124.3),"GŁOŚNE DŹWIĘKI",82,TXT,108),(w('ręce',127.5)-.2,"MROWIENIE RĄK",82,TXT,108),(w('mięśnie',128.4)-.2,"SKACZĄCE MIĘŚNIE",82,TXT,108),(w('podłoga',129.1),"FALUJĄCA PODŁOGA",82,TXT,108),(w('szybę',139.4)-.7,"WSZYSTKO JAK PRZEZ SZYBĘ",82,GL,108))
ps(w('Heather',149.3)-.1,156.4,"PROF. HEATHER ASHTON","przez 12 lat prowadziła poradnię odstawiania tych leków")
sc('swiatlo',w('Pomyśl',193.3),204.75,w('Otwierasz',197.3),w('Słońce',200.8),w('przyzwyczaić',204)-.5)
sc('mozdzek',w('część',208)-.6,216.4,w('Móżdżek',211.6)-.2,w('Móżdżek',211.6)+.6,w('działają',215)-.8)
pa(w('Czujesz',239.7)-.2,249.7,(w('Czujesz',239.7),"CZUJESZ, ŻE SIĘ ROZPADASZ",88,TXT,150),(w('znam',246.5)-.5,"„JA TO ZNAM.",110,GL,130),(w('część',248)-.4,"TO CZĘŚĆ DROGI”",110,GL,120))
pa(w('Każdy',252.8)-.2,264.2,(w('Każdy',252.8),"NOWY OBJAW?",120,RED,140),(w('powiedzieć',254.9)-.2,"POWIEDZ LEKARZOWI",100,RED,140),(w('Omdlenie',256.7),"~omdlenie",58,TXT,80),(w('ból',257.4),"~ból w klatce piersiowej",58,TXT,80),(w('niepokoi',259.6)-.5,"~coś, co Cię mocno niepokoi",58,TXT,80),kol=RED)
ps(w('Druga',265)-.1,270.0,"2. TWÓJ LĘK CZY ODSTAWIENIE?","trzy tropy, które warto zauważyć")
pa(w('trzy',284.3)-.3,293.6,(w('trzy',284.3),"3 TROPY",170,GL,190),(w('zagarek',290.3),"ZEGAREK",130,TXT,130),(w('Kiedy',292.1),"~o której przychodzi lęk?",56,MUT,80))
sc('zegarek',w('Krótko',299.3)-.1,311.0,w('małe',308)-.2)
pa(w('Drugi',337.9)-.1,359.7,(w('Drugi',337.9),"TROP DRUGI",70,MUT,1),(w('coś',339.9),"COŚ NOWEGO",130,GL,150),(w('mrowi',346.6),"~mrowienie twarzy",58,TXT,84),(w('przeszkadza',347.7),"~przeszkadza światło",58,TXT,84),(w('wrażenie',349.9),"~świat wydaje się nierealny",58,TXT,110),(w('może',357.8)-.1,"TO MOŻE BYĆ LEK",100,TXT,110))
pa(w('trzeci',361)-.2,376.2,(w('trzeci',361),"TROP TRZECI",70,MUT,1),(w('fale',362),"FALE",170,GL,190),(w('południe',372)-.1,"W POŁUDNIE DA SIĘ ŻYĆ",84,TXT,112),(w('wieczorem',374.2),"WIECZOREM ZNOWU DNO",84,TXT,112))
pa(w('Zapisuj',376.5)-.1,390.7,(w('Zapisuj',376.5),"ZAPISUJ",160,GL,170),(w('Godzina',377.4),"~godzinę",60,TXT,84),(w('co',378.2),"~co czujesz",60,TXT,84),(w('kiedy',378.9),"~kiedy była tabletka",60,TXT,120),(w('lekarza',385.6)-.6,"Z TĄ KARTKĄ DO LEKARZA",88,GL,110))
S.append(('k',m(w('kliknij',393.3)-.2),m(400.9)))
ps(w('Skoro',401.7),407.9,"3. FALE I OKNA","najważniejsze, jeśli jesteś w trakcie")
sc('schody',w('wygląda',409.8)-.2,415.9,w('schody',410.4),900)
sc('schody',w('to',421)-.2,428.1,w('schody',421.6)-.5,w('morze',422.6)-.3)
pa(w('okno',444.4)-.9,457.9,(w('okno',444.4)-.1,"OKNO",210,GL,190),(w('godzina',447.9),"~godzina, w której jest normalnie",54,TXT,130),(w('zapisz',453.6)-.1,"ZAPISZ JE Z DATĄ",104,TXT,120))
sc('okna',w('potem',459.8)-.1,467.8,w('fale',464.6),w('dłuższe',460.9)-.3)
pa(w('pomyśl',481.6),494.0,(w('fala',482.6)-.5,"„TO JEST FALA.",110,GL,130),(w('poprzednia',483.4),"POPRZEDNIA TEŻ ODESZŁA”",96,GL,160),(w('środku',489.7)-.2,"W ŚRODKU FALI",76,TXT,96),(w('nie',490.7),"NIE PODEJMUJ DECYZJI",76,TXT,96))
ps(w('Czwarta',494.4),500.0,"4. CO TABLETKA ZABRAŁA PO CICHU?","ścisza wszystko, radość też")
sc('szyba',w('dzieci',517)-.1,530.6,w('szybą',523.2)-.3,w('pękać',526.4)-.3,w('zły',519.9))
pa(w('nie',568.2)-.6,579.9,(w('nie',568.2)-.2,"TO NIE ZNACZY, ŻE JEST GORZEJ",90,TXT,140),(w('znowu',572.1)-.4,"ZNOWU CZUJESZ",140,GL,150),(w('siedź',574.3)-.3,"~nie siedź z tym sam",60,TXT,80))
ps(w('piąta',580.5)-.1,585.6,"5. CZEGO TABLETKA NIE NAUCZYŁA?","jedno ćwiczenie na lęk")
pa(w('To',607)-.1,613.9,(w('słabość',608)-.5,"TO NIE SŁABOŚĆ",110,TXT,140),(w('brak',609.8)-.2,"TO BRAK TRENINGU",110,GL,150),(w('trening',611.4),"~a trening da się nadrobić",58,TXT,80))
pa(w('Nie',626.6)-.1,649.7,(w('Nie',626.6),"NIE UCIEKAJ. STAŃ.",92,GL,124),(w('opuść',630.2),"OPUŚĆ RAMIONA",92,TXT,124),(w('rozluźnij',631.3),"ROZLUŹNIJ DŁONIE",92,TXT,124),(w('oddychaj',632.4),"ODDYCHAJ WOLNO, NISKO",92,TXT,124),(w('poczekaj',642)-.2,"POCZEKAJ",92,TXT,120))
pa(w('uciekniesz',651.4)-.3,665.6,(w('uciekniesz',651.4),"UCIEKNIESZ",80,TXT,84),(w('sklep',654.4)-.2,"~„sklep jest niebezpieczny”",56,RED,150),(w('zostaniesz',656.4),"ZOSTANIESZ",110,GL,100),(w('strasznie',658.9)-.3,"~„było strasznie i minęło”",60,GL,80))
sc('oddech',w('Opuść',666.3)-.1,675.2,w('wdech',667.6),w('długi',669.7)-.2)
ps(w('Kanadzie',679.9)-.1,686.4,"BADANIE EMPOWER, KANADA","JAMA Internal Medicine, 2014")
sc('badanie',w('Minęło',700.2)-.1,711.1,w('5',705.4)-.1,w('27',709)-.2)
pa(w('wiedza',725.9)-.1,732.2,(w('wiedza',725.9),"WIEDZA",170,GL,190),(w('zdejmuje',726.4),"ZDEJMUJE STRACH",130,TXT,130))
pa(w('ktoś',736)-.3,758.6,(w('ktoś',736),"BIERZE KTOŚ BLISKI?",96,GL,140),(w('chowaj',738.2)-.2,"~nie chowaj i nie wyrzucaj tabletek",52,TXT,86),(w('weź',744)-.1,"~nie mów: „weź się w garść”",52,TXT,130),(w('fala',752)-.6,"„TO FALA?",96,GL,112),(w('posiedzieć',753.2)-.3,"MAM POSIEDZIEĆ OBOK?”",96,GL,110))
ps(w('wesprzeć',767)-.3,774.0,"PATRONITE.PL/KTOTYJESTES","już od 5 zł miesięcznie, link w opisie")
pa(w('bezpłatną',784.2)-.4,793.7,(w('bezpłatną',784.2),"BEZPŁATNA ROZMOWA",116,GL,140),(w('15',785.4),"15 MINUT, PRZEZ TELEFON",84,TXT,124),(w('przygotowywać',790.6)-.3,"~nie musisz się przygotowywać",56,MUT,80))
ps(w("Link",819.4),823.4,"BEZPŁATNA ROZMOWA","link do zapisu w pierwszym komentarzu")
pa(w('na',824.7)-.2,833.9,(w('na',824.7),"NA ILE MIAŁA BYĆ?",112,TXT,140),(w('ile',826.6)-.1,"ILE JUŻ TRWA?",130,GL,160),(w('Tylko',828.5),"~napisz w komentarzu, bez podawania dawek",48,TXT,80))
sc('most',w('Tabletka',834.3)-.1,841.1,w('mostem',835.7)-.2,w('nie',836.5)-.2)
pa(w('masz',846.6)-.2,858.3,(w('masz',846.6),"NIE ZOSTAWAJ Z TYM SAM",84,TXT,150),(w('116',852.3)-.5,"116 123",170,GL,150),(w('116',852.3)-.3,"~telefon zaufania dla dorosłych",46,TXT,140),(w('112',854)-.1,"112",170,RED,150),(w('112',854),"~zagrożenie życia",46,TXT,70),kol=RED)
S.sort(key=lambda x:x[1])
if __name__=='__main__':
    print(len(cuts),'ciec; film',round(DUR/60,2),'min; plansza o',TI); print('ujec',len(UJ))
    for a,b in zip(S,S[1:]):
        if a[2]>b[1]+.001: print('NAKLADA',a[:3],a[3],b[:3],b[3])
    for x in S: print(x[0],round(x[1],2),round(x[2]-x[1],1),x[3] if x[0] in 'sb' else (x[3][0][1] if x[0]=='p' else ''), [round(c,1) for c in (x[4] if x[0]=='s' else [l[0] for l in x[3]] if x[0]=='p' else [])])
