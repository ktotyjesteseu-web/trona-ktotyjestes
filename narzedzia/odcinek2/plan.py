import json,numpy as np
from sc2 import GL,TXT,RED,MUT
F=25; r=np.load('rms.npy'); on=r>-46; n=len(r)
WD=[(a,b,w.strip()) for s in json.load(open('tr.json')) for a,b,w in s['w']]
CIS=[];i=0
while i<n:
    if not on[i]:
        j=i
        while j<n and not on[j]: j+=1
        if j-i>=40: CIS.append((i/100,j/100))
        i=j
    else: i+=1
def w(t):
    """czas startu slowa ~t (sekundy zrodla); jesli w ciszy - koniec ciszy"""
    a=min((x[0] for x in WD),key=lambda a:abs(a-t)); assert abs(a-t)<.12,(t,a)
    for p,q in CIS:
        if p-.05<=a<q: a=q
    return a
WYT=[(126.55,127.72)]; TEMAT=[56.0,135.8,202.5,261.9,305.3,312.9,371.8,451.4,478.4,538.6,588.9,631.8,674.2,709.7]
cuts=list(WYT)
for a,b in CIS:
    if any(a<q and b>p for p,q in WYT): continue
    if b<.5 or a>741.9: continue
    pw=[x for x in WD if x[1]<=a+.45 and x[0]<a]; kon=bool(pw) and pw[-1][2][-1] in '.?!'
    cel=.85 if any(abs(b-t)<.6 for t in TEMAT) else .50 if kon else .34
    if 373<a<414 or a>712: cel=max(cel,.72)          # historia i final: wiecej oddechu
    d=b-a
    if d>cel+.14: L=cel*.45; cuts.append((a+L,b-(cel-L)))
cuts=sorted((round(a*F)/F,round(b*F)/F) for a,b in cuts); KON=742.6
keep=[];t=0
for a,b in cuts:
    if a>t: keep.append((t,a))
    t=max(t,b)
keep.append((t,KON))
HOOK=round((w(25.5)-.12)*F)/F; INTRO,OUTRO=3.6,12.0
k2=[]
for a,b in keep:
    if a<HOOK<b: k2+=[(a,HOOK),(HOOK,b)]
    else: k2.append((a,b))
keep=k2; SEG=[];o=0.;TI=None
for a,b in keep:
    if TI is None and a>=HOOK-.001: TI=o; o+=INTRO
    SEG.append((a,b,o)); o=round((o+b-a)*F)/F
KONIEC=o; DUR=o+OUTRO
def m(t):
    for a,b,q in SEG:
        if t<a: return q
        if t<=b: return q+t-a
    return KONIEC
UJ=[];k='M';last=-9
for i,(a,b,q) in enumerate(SEG):
    prz=a-SEG[i-1][1] if i else 9
    if i==0 or (prz>.1 and q-last>=4.2): k='B' if k=='M' and i else 'M'; last=q; UJ.append((q,k))
def uj(t):
    j=max(i for i,(q,_) in enumerate(UJ) if q<=t+1e-6); q,k=UJ[j]; return k,t-q
S=[]
def W_(t): return m(w(t))
def sc(nm,a,b,*c): S.append(('s',m(a),m(b),nm,[W_(x)-m(a) for x in c]))
def pa(a,b,*L,kol=GL): S.append(('p',m(a),m(b),[(W_(t)-.12-m(a),x,sz,co,od) for t,x,sz,co,od in L],kol))
def ps(a,b,x,y): S.append(('b',m(a),m(b),x,y))
def de(a,b,*L,mood=0): S.append(('d',m(a),m(b),[(W_(t)-.10-m(a),x,sz,co,X,Y,al) for t,x,sz,co,X,Y,al in L],mood))
def kom(a,b,ws,sub): S.append(('c',m(a),m(b),[(W_(t)-.1-m(a),x) for t,x in ws],sub))
# --- zaczepka
kom(0,5.95,[(0.0,"Mam"),(.6,"objawy"),(1.0,"od"),(1.3,"dziesięciu"),(1.7,"miesięcy."),(3.0,"Jak"),(3.2,"długo"),(3.6,"jeszcze"),(4.0,"to"),(4.2,"piekło"),(4.5,"będzie"),(4.8,"trwać?")],"komentarz widza")
de(8.35,11.2,(8.4,"NIKT",330,RED,795,640,1),(9.9,"WPROST",330,TXT,1125,640,-1))
pa(12.7,25.2,(14.0,"ILE TO TRWA?",112,TXT,150),(16.7,"KIEDY WRACA GŁOWA?",112,TXT,150),(20.5,"DZIEŃ, W KTÓRYM",70,MUT,100),(21.0,"SIĘ ZŁAMAŁEM",140,RED,140))
# --- zasada
ps(25.6,31.3,"MAREK ŚRODZIŃSKI","brałem klonazepam i z niego zszedłem")
pa(35.1,41.2,(35.3,"NIE NAGLE",140,RED,160),(37.4,"NIE SAM",140,RED,160),(39.2,"POWOLI I Z LEKARZEM",96,GL,110),kol=RED)
pa(41.4,46.1,(41.5,"DRGAWKI",84,TXT,108),(42.3,"UTRATA PRZYTOMNOŚCI",84,TXT,108),(43.8,"MAJACZENIE",84,TXT,130),(45.0,"DZWOŃ 112",150,RED,150),kol=RED)
pa(49.8,55.4,(50.0,"ZATRZYMAJ TEN FILM",76,TXT,120),(51.0,"I ZADZWOŃ",76,TXT,170),(53.1,"116 123",190,GL,100),(53.7,"~telefon zaufania dla dorosłych",46,TXT,50))
# --- ile to trwa
de(55.8,58.35,(56.0,"ILE TO",330,TXT,795,640,1),(56.5,"TRWA?",330,GL,1125,640,-1))
sc('spada',60.2,66.0,60.5,61.3)
ps(66.8,71.5,"PROF. HEATHER ASHTON","latami pomagała ludziom schodzić z tych leków")
sc('setka',71.7,79.3,72.6)
pa(79.5,87.4,(79.6,"LĘK SŁABNIE",110,TXT,100),(81.0,"~mniej więcej przez rok",56,GL,150),(82.0,"SEN WRACA",110,TXT,100),(83.9,"~pół roku, czasem rok",56,GL,120))
de(95.7,99.6,(96.1,"SŁABNIE",420,GL,960,440,0))
sc('rosnie',104.3,114.4,109.7,111.7)
pa(119.2,126.4,(121.4,"DRUGI MIESIĄC",120,MUT,150),(119.8,"DZIŚ JEST TAK SAMO?",96,TXT,150),(123.8,"CZY JUŻ ZAPOMNIAŁEŚ?",96,GL,100))
pa(131.1,134.6,(131.7,"IDŹ Z TYM DO LEKARZA",96,GL,130),(132.6,"~nie wszystko jest od odstawienia",52,TXT,60))
# --- pierwszy tydzien
de(135.7,139.0,(136.0,"PIERWSZY",330,TXT,795,640,1),(137.3,"TYDZIEŃ",330,GL,1125,640,-1))
sc('tydzien',140.6,156.0,143.9,145.4,150.0,147.6,154.7)
sc('polowa',158.9,170.95,165.7,169.5)
sc('radio',171.0,179.6,174.4)
sc('trzy',180.1,193.2,183.9,186.8,190.7)
de(199.1,202.0,(199.3,"RADIO UCICHŁO",250,GL,960,420,0))
# --- pierwszy dzien
de(205.2,209.4,(205.5,"SZCZĘŚLIWY",330,GL,795,640,1),(206.9,"PRZERAŻONY",330,RED,1125,640,-1))
sc('forum',234.9,242.8,235.4,239.2)
pa(259.1,261.6,(259.3,"MIAŁEM NA CZYM STANĄĆ",92,GL,100))
# --- wraca glowa
de(261.7,264.0,(261.9,"KIEDY WRACA",330,TXT,795,640,1),(262.7,"GŁOWA?",330,GL,1125,640,-1))
pa(271.0,280.3,(273.3,"SKUPIENIE",120,TXT,150),(274.3,"PAMIĘĆ",120,GL,150),(276.5,"~coraz mniej przypomnień w telefonie",50,TXT,60))
sc('slowo',283.2,288.0,284.8,286.5)
sc('zegar',295.6,304.95,295.8,297.3,301.0)
S.append(('k',W_(308.1)-.2,m(311.9)))
# --- badania
pa(316.7,330.0,(317.3,"BRALI 8 LAT",120,TXT,150),(321.1,"PO 12 TYGODNIACH",92,GL,130),(324.1,"~proste zadania robili szybciej",56,TXT,84),(328.2,"~i czuli się mniej przymuleni",56,TXT,110),(328.8,"~badanie: Rickels i in., 1999",36,MUT,50))
sc('noc',331.5,344.4,334.9,338.9,341.8)
pa(352.4,358.1,(353.2,"TO NIE DOWÓD,",92,TXT,112),(354.0,"ŻE NIE UMIESZ SPAĆ",92,TXT,160),(356.3,"TO SZÓSTY TYDZIEŃ",104,GL,100))
pa(360.2,371.0,(360.4,"POZNAWCZO-BEHAWIORALNA",70,GL,96),(361.9,"TERAPIA BEZSENNOŚCI",92,GL,140),(365.2,"~sen bez tabletek, dobre wyniki badań",50,TXT,120),(368.9,"ZAPYTAJ LEKARZA",92,TXT,90))
# --- zlamalem sie
de(374.0,377.0,(374.2,"RAZ SIĘ",330,TXT,795,640,1),(374.6,"ZŁAMAŁEM",330,RED,1125,640,-1),mood=1)
de(389.2,390.7,(389.4,"JEDNA TABLETKA",250,TXT,960,400,0),mood=1)
de(396.6,398.2,(396.9,"PAMIĘĆ",350,GL,960,440,0),mood=1)
de(403.1,404.5,(403.6,"ZNOWU BRANIE",270,RED,960,400,0),mood=1)
de(404.5,405.9,(404.9,"ZNOWU LICZENIE",250,RED,960,400,0),mood=1)
de(405.9,408.5,(406.5,"CAŁA GŁOWA ZAJĘTA",230,RED,960,400,0),mood=1)
pa(417.8,426.3,(417.9,"JEDNA TABLETKA",100,TXT,130),(420.4,"~ja miałem szczęście",56,TXT,150),(422.9,"U WIELU OD NIEJ",92,RED,112),(424.3,"ZACZYNA SIĘ OD NOWA",92,RED,90),kol=RED)
de(431.7,433.5,(432.1,"NIE PRZEPADŁO",280,GL,960,420,0))
pa(433.6,437.3,(434.3,"POWIEDZ JEDNEJ OSOBIE",92,TXT,150),(436.4,"POWIEDZ LEKARZOWI",92,GL,100))
pa(440.1,450.8,(441.4,"NIE RZUCAJ",130,RED,140),(441.9,"Z DNIA NA DZIEŃ",92,RED,190),(447.3,"„WRÓCIŁEM.",84,TXT,104),(448.9,"CHCĘ ZEJŚĆ JESZCZE RAZ”",84,TXT,90),kol=RED)
sc('siedem',454.0,467.5,459.7)
pa(471.9,477.5,(473.6,"NIE JESTEŚ SŁABY",104,TXT,150),(475.2,"JESTEŚ W DUŻEJ GRUPIE",92,GL,100))
sc('drzwi',478.3,512.5,482.4,492.6,500.0,509.4)
pa(512.7,538.0,(513.1,"1. LISTEK DO APTEKI",92,GL,76),(514.7,"~gdy lekarz potwierdzi, że odstawianie skończone",40,TXT,130),(521.9,"2. „MIAŁEM PROBLEM",84,GL,96),(522.9,"Z BENZODIAZEPINAMI”",84,GL,76),(522.9,"~powiedz to każdemu lekarzowi",40,TXT,130),(526.6,"3. DWA IMIONA NA KARTCE",84,GL,76),(528.3,"~zadzwonisz, gdy życie przywali",40,TXT,50))
# --- lek
pa(542.0,545.9,(542.2,"ŻYCIE BEZ TABLETKI",92,TXT,130),(543.7,"TO NIE ŻYCIE BEZ LĘKU",92,GL,100))
sc('lek35',546.1,560.5,554.3,558.7)
pa(571.0,579.2,(572.1,"LĘK MA POWÓD",110,TXT,150),(575.4,"ZAJMIJ SIĘ NIM",110,GL,130),(577.1,"~z kimś, kto się na tym zna",54,TXT,60))
sc('wakacje',583.2,588.5,584.2,586.3)
# --- cwiczenie
de(588.8,591.6,(588.9,"ZRÓBMY TO",330,TXT,795,640,1),(589.8,"RAZEM",330,GL,1125,640,-1))
pa(591.9,609.1,(592.8,"NAJGORSZY DZIEŃ",104,TXT,130),(597.2,"~czego wtedy nie dałeś rady?",56,TXT,170),(600.2,"JEDNA RZECZ,",96,GL,116),(601.9,"KTÓRĄ ROBISZ DZIŚ",96,GL,100),(605.3,"~może być śmiesznie mała",52,MUT,50))
pa(610.6,621.9,(612.2,"CO PIERWSZE",112,TXT,134),(613.0,"DO CIEBIE WRÓCIŁO?",112,GL,150),(614.5,"~napisz w komentarzu, bez dawek",50,TXT,100),(616.8,"~ktoś przeczyta to w nocy",50,MUT,50))
# --- 30 lat
kom(631.7,636.0,[(633.5,"Biorę"),(633.6,"od"),(633.9,"30"),(634.3,"lat."),(634.6,"Nie"),(634.8,"mam"),(634.9,"już"),(635.1,"nadziei.")],"komentarz widza")
sc('polowa2',641.6,650.2,643.6,645.9,648.0)
pa(650.9,655.6,(651.6,"NIE CAŁE ŻYCIE",96,MUT,140),(653.9,"JEDNA WIZYTA",140,GL,100))
pa(661.0,669.3,(661.5,"„PRZECIEŻ JUŻ PO WSZYSTKIM”",80,RED,60),(662.4,"~tak nie mów",46,MUT,170),(664.9,"„WIDZĘ, ŻE WYSZEDŁEŚ",84,GL,100),(666.0,"NA SPACER”",84,GL,60))
# --- zaproszenie
pa(674.1,690.7,(675.0,"POGADAJMY",130,TXT,150),(676.4,"KTOTYJESTES.EU/ZAPISY",92,GL,130),(680.7,"15 MINUT, PRZEZ TELEFON",70,TXT,96),(682.7,"~za darmo; w trakcie, rok po albo po nawrocie",42,MUT,50))
ps(700.2,705.6,"PATRONITE.PL/KTOTYJESTES","już od 5 zł miesięcznie, link w opisie")
de(711.0,713.4,(711.7,"„JEST NORMALNIE”",250,GL,960,410,0))
de(727.9,729.7,(728.1,"KIEDY TO",330,TXT,795,640,1),(728.5,"MINIE?",330,GL,1125,640,-1))
EK=m(737.4)
S.append(('e',EK,KONIEC))
S.sort(key=lambda x:x[1])
if __name__=='__main__':
    print(len(cuts),'ciec; film',round(DUR/60,2),'min =',DUR,'; plansza o',TI,'koniec',KONIEC,'EK',EK,'ujec',len(UJ))
    for a,b in zip(S,S[1:]):
        if a[2]>b[1]+.001: print('NAKLADA',a[:3],b[:3])
    for x in S:
        L=x[4] if x[0]=='s' else [l[0] for l in x[3]] if x[0] in 'pdc' else []
        print(x[0],round(x[1],2),round(x[2]-x[1],1),x[3] if x[0] in 'sb' else (x[3][0][1] if x[0] in 'pdc' else ''),[round(c,1) for c in L], 'UWAGA' if L and max(L)>x[2]-x[1]-.7 else '')
