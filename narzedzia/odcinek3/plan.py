import json,numpy as np
from sc3 import GL,TXT,RED,MUT
F=30; on=np.load('on.npy'); n=len(on)
WD=[(a,b,w.strip()) for s in json.load(open('tr.json')) for a,b,w in s['w']]
WD=[(227.1,227.67,'Nagroda.') if abs(x[0]-230.0)<.05 else x for x in WD]; WD=[(758.4,758.9,x[2]) if abs(x[0]-759.2)<.1 else (777.31,778.0,x[2]) if abs(x[0]-778.22)<.05 else (723.16,723.5,x[2]) if abs(x[0]-723.6)<.05 else (837.0-1.1,836.43,x[2]) if abs(x[0]-836.6)<.05 else x for x in WD]; WD.sort(); LOGW=[]
CIS=[];i=0
while i<n:
    if not on[i]:
        j=i
        while j<n and not on[j]: j+=1
        if j-i>=40: CIS.append((i/100,j/100))
        i=j
    else: i+=1
def w(t,tol=.35):
    """poczatek slowa najblizszego t; gdy w ciszy - koniec ciszy"""
    a=min((x[0] for x in WD),key=lambda a:abs(a-t)); LOGW.append((t,a,[x[2] for x in WD if x[0]==a][0]))
    for p,q in CIS:
        if p-.05<=a<q-.02: a=q
    return a
POC,KON=30.05,879.25
TEMAT=[59.9,66.5,88.6,105,123.8,181.6,189.4,218.2,252.4,262.6,288.4,320,340.7,353.9,396.2,404,468.2,518.7,588,599.3,620.7,656.8,663,681.4,710,733.2,820,828.4,850.5,857.4]
PAUZY=[(225.9,1.3),(227.9,1.5),(248.9,.9),(250.5,1.2),(412.9,1.7),(717.6,1.0),(741.9,.8),(757.5,1.9),(759.9,1.3),(777.3,1.0),(802.3,1.3),(812.2,1.0),(827.9,1.0),(874.3,.8),(876.5,1.0)]
cuts=[]
for a,b in CIS:
    if b<=POC or a>=KON: continue
    a=max(a,POC); b=min(b,KON)
    pw=[x for x in WD if x[1]<=a+.45 and x[0]<a]; kon=bool(pw) and pw[-1][2][-1:] in '.?!'
    cel=.80 if any(abs(b-t)<.6 for t in TEMAT) else .48 if kon else .32
    if a>733: cel=max(cel,.70 if kon else .45)
    for p,c in PAUZY:
        if a-.5<=p<=b+.3: cel=c
    d=b-a
    if b>=KON-.01: cuts.append((a+.25,KON)); continue
    if d>cel+.14: L=cel*.45; cuts.append((a+L,b-(cel-L)))
cuts=sorted((round(a*F)/F,round(b*F)/F) for a,b in cuts)
keep=[];t=round(POC*F)/F
for a,b in cuts:
    if a>t: keep.append((t,a))
    t=max(t,b)
keep=[x for x in keep+[(t,KON)] if x[1]-x[0]>.08]
HOOK=round((w(60.0)-.12)*F)/F; INTRO,OUTRO=3.6,14.0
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
    if i==0 or (prz>.1 and q-last>=4.6): k='B' if k=='M' and i else 'M'; last=q; UJ.append((q,k))
def uj(t):
    j=max([i for i,(q,_) in enumerate(UJ) if q<=t+1e-6] or [0]); q,k=UJ[j]; return k,t-q
S=[]
def W_(t): return m(w(t))
def sc(nm,a,b,*c): S.append(('s',m(w(a))-.12,m(b),nm,[W_(x)-m(w(a))+.12 for x in c]))
def pa(a,b,*L,kol=GL): a_=m(w(a))-.15; S.append(('p',a_,m(b),[(W_(t)-.12-a_,x,sz,co,od) for t,x,sz,co,od in L],kol))
def ps(a,b,x,y): S.append(('b',m(a),m(b),x,y))
def de(a,b,*L,mood=0): a_=m(w(a))-.15; S.append(('d',a_,m(b),[(W_(t)-.10-a_,x,sz,co,X,Y,al) for t,x,sz,co,X,Y,al in L],mood))
def kom(a,b,ws,sub): a_=m(w(a))-.15; S.append(('c',a_,m(b),[(W_(t)-.1-a_,x) for t,x in ws],sub))
def WN(a,b): return [(x[0],x[2]) for x in WD if a<=x[0]<b]
L1,R1=(795,640,1),(1125,640,-1)
# --- zaczepka
kom(30.3,34.9,WN(30,34.5),"znasz to zdanie?")
de(40.2,44.6,(42.0,"30 DNI",330,GL,*L1),(43.9,"PUŁAPKA",330,RED,*R1))
pa(45.2,55.3,(46.0,"TRZY PYTANIA",120,TXT,150),(50.5,"31. DZIEŃ",170,GL,120),(52.5,"~o tym prawie nikt nie mówi",52,MUT,50))
de(55.4,58.95,(57.0,"JEDEN",330,TXT,*L1),(57.4,"PONIEDZIAŁEK",330,GL,*R1))
# --- zasada
ps(60.1,64.6,"MAREK ŚRODZIŃSKI","nie jestem lekarzem; piłem i przestałem")
pa(68.9,75.6,(69.1,"PIJESZ CODZIENNIE?",84,TXT,130),(71.6,"NIE ODSTAWIAJ NAGLE",92,RED,120),(74.3,"NAJPIERW LEKARZ",104,GL,100),kol=RED)
pa(76.3,84.9,(77.6,"DRGAWKI",84,TXT,108),(78.5,"MAJACZENIE",84,TXT,108),(80.1,"UTRATA PRZYTOMNOŚCI",84,TXT,130),(83.0,"DZWOŃ 112",150,RED,150),kol=RED)
# --- gdzie pulapka
de(94.6,97.1,(95.9,"PO CO",400,GL,*L1),(96.3,"TO ROBISZ?",330,TXT,*R1))
pa(97.4,103.9,(99.1,"ŻEBY COŚ ZMIENIĆ",96,GL,160),(102.2,"ŻEBY COŚ UDOWODNIĆ",96,RED,100))
sc('papier',108.0,118.6,110.4,113.5,116.0)
kom(119.0,123.2,WN(119,122.8),"przez następne 11 miesięcy")
# --- poniedzialek
sc('poniedz',123.9,140.2,126.4,128.9,131.4,132.6,135.3)
sc('odkiedy',140.8,151.8,142.2,145.4,148.5)
de(160.4,165.0,(160.5,"DECYZJA?",330,GL,*L1),(163.6,"POZWOLENIE",330,RED,*R1))
sc('czwartek',165.4,171.6,168.0,169.8,170.6)
# --- Andrzej
sc('apka',205.9,217.7,209.1,210.3,211.5,213.0,215.6)
de(218.3,223.9,(219.2,"1 LUTEGO",330,TXT,*L1),(222.5,"W NAGRODĘ",330,RED,*R1))
de(227.1,231.6,(227.2,"NAGRODA",430,RED,960,440,0))
sc('kara',234.9,243.7,237.0,241.0)
de(244.3,250.6,(244.5,"NIE PRZESTAŁ",330,TXT,*L1),(246.1,"CZEKAŁ",400,RED,*R1))
# --- badania
pa(264.8,281.4,(266.2,"„SUCHY STYCZEŃ”",100,TXT,140),(270.0,"PONAD 800 OSÓB",100,GL,140),(273.3,"PÓŁ ROKU PÓŹNIEJ:",70,TXT,96),(274.0,"PILI MNIEJ",130,GL,76),(275.6,"~de Visser i in., 2016",36,MUT,50))
pa(295.2,305.0,(296.0,"NAJŁATWIEJ WYTRWALI",80,TXT,104),(298.0,"CI, KTÓRZY RZADKO",84,GL,100),(298.3,"SIĘ UPIJALI",84,GL,100))
# --- trzy pytania
sc('lampki',314.2,319.5,316.6)
pa(320.0,330.6,(320.3,"1.",150,GL,140),(321.4,"ILE RAZY DZIENNIE",92,TXT,112),(322.2,"LICZYSZ,",92,TXT,112),(322.8,"ILE ZOSTAŁO?",92,GL,50))
sc('stol',330.9,340.0,333.6,336.0)
pa(340.8,345.3,(341.2,"2.",150,GL,140),(342.1,"CO PLANUJESZ",92,TXT,112),(343.6,"NA PIERWSZY DZIEŃ PO?",92,GL,50))
sc('meta',345.5,353.7,349.9,351.9)
pa(354.0,370.8,(354.4,"3.",150,GL,140),(356.2,"JAKI JESTEŚ",110,TXT,130),(356.8,"BEZ ALKOHOLU?",110,GL,140),(364.9,"~spokojniejszy? czy wściekły?",52,TXT,50))
sc('uciszal',371.0,387.9,375.9,377.0,380.6,386.1)
de(389.9,395.5,(390.7,"MIEJSCE,",330,TXT,*L1),(393.5,"OD KTÓREGO ZACZNIESZ",330,GL,*R1))
S.append(('k',W_(399.7)-.2,m(402.9)))
# --- zaciskanie
sc('piwo',407.8,424.2,411.2,415.2,418.3,422.9)
sc('szwecja',425.1,451.6,426.5,435.5,439.0,443.2,447.6)
pa(455.5,467.9,(456.2,"„NIE BĘDĘ PIĆ W SOBOTĘ”",80,RED,70),(457.3,"~ucieczka",50,MUT,150),(458.3,"„W SOBOTĘ O ÓSMEJ",84,GL,100),(460.0,"JADĘ Z SYNEM NA BASEN”",84,GL,70),(461.4,"~kierunek",50,TXT,50))
# --- bliscy
kom(476.4,479.9,WN(476.3,479.2),"mąż, żona, syn")
pa(486.6,497.4,(488.2,"„I TAK WRÓCISZ”",84,RED,60),(488.4,"~tak nie mów",46,MUT,150),(491.2,"„CIESZĘ SIĘ,",84,GL,98),(492.5,"ŻE NIE PIŁEŚ”",84,GL,140),(495.8,"„JAKI MASZ PLAN NA LUTY?”",92,TXT,60))
de(511.4,518.0,(512.0,"MASZ PRAWO SIĘ BAĆ",300,TXT,960,370,0))
# --- 4 rzeczy
pa(528.4,546.4,(528.7,"1. DOKOŃCZ ZDANIE",92,GL,140),(531.0,"„NIE PIJĘ,",120,TXT,140),(533.0,"BO CHCĘ…”",120,GL,120),(535.0,"~nie „bo muszę”, nie „bo żona”",50,MUT,50))
sc('zeszyt',547.0,568.0,551.0,556.5,558.0,559.8,566.0)
pa(568.3,580.55,(569.0,"3. POWIEDZ JEDNEJ OSOBIE",84,GL,150),(577.8,"„ZAPYTAJ MNIE",100,TXT,116),(579.5,"O TO ZA TYDZIEŃ”",100,TXT,60))
pa(581.0,587.3,(581.5,"4. ZAPLANUJ",100,GL,210),(584.0,"31. DZIEŃ",220,TXT,60))
# --- 31 dzien
sc('dzien31',588.4,598.7,589.6,592.6,595.0,597.0)
pa(599.5,604.9,(601.2,"„CZY JUŻ MOGĘ?”",100,RED,150),(603.2,"„CZEGO SIĘ",110,GL,122),(603.5,"DOWIEDZIAŁEM?”",110,GL,60))
pa(605.6,619.6,(607.4,"BYŁO ŁATWO",130,GL,150),(614.0,"TO NIE WRACAJ",104,TXT,130),(616.8,"~nie musisz być alkoholikiem, żeby nie pić",42,MUT,50))
pa(620.8,639.0,(622.0,"BYŁO TRUDNO",130,RED,150),(629.4,"RÓWNIE CENNE",104,TXT,140),(634.0,"TO NIE SPRAWA",84,GL,98),(634.8,"SILNEJ WOLI",84,GL,60))
pa(639.1,649.5,(640.0,"PORADNIA LECZENIA",92,TXT,110),(640.7,"UZALEŻNIEŃ",92,TXT,130),(642.6,"BEZPŁATNIE",104,GL,118),(643.8,"BEZ SKIEROWANIA",104,GL,60))
kom(650.9,656.3,WN(650.8,655.7),"zdanie na wejście")
# --- potkniecie
sc('przebranie',671.2,680.5,673.2,677.9,679.0)
sc('dwalata',681.6,692.1,682.8,689.0)
pa(695.6,700.2,(695.8,"10 DNI TO 10 DNI",112,TXT,160),(699.2,"SĄ TWOJE",150,GL,100))
de(704.4,709.3,(704.6,"DZISIAJ",400,GL,*L1),(705.5,"PO POŁUDNIU",330,TXT,*R1))
# --- razem
pa(714.1,732.2,(715.0,"ILE RAZY ZACZYNAŁEŚ",84,TXT,104),(716.6,"OD PONIEDZIAŁKU?",92,GL,170),(724.6,"NAPISZ LICZBĘ",120,TXT,100),(725.8,"~w komentarzu, wystarczy sama liczba",48,MUT,50))
# --- moj poniedzialek
sc('kartka',753.3,760.95,753.5,759.3)
pa(768.0,779.6,(769.0,"1. DIAGNOZA",110,TXT,140),(770.0,"~depresja",64,MUT,170),(777.4,"I UZALEŻNIENIE",120,GL,80))
pa(785.6,790.0,(785.9,"2. CÓRECZKA",120,GL,110),(787.5,"~miała się niedługo urodzić",54,TXT,50))
de(795.1,799.75,(797.8,"OD KACA, WSTYDU, PICIA",280,RED,960,400,0))
de(800.1,803.4,(801.0,"DO KOGOŚ",430,GL,960,440,0))
de(814.0,819.6,(816.9,"DO KOGO?",330,GL,*L1),(817.3,"DO CZEGO?",330,GL,*R1))
# --- zaproszenie
pa(828.6,841.3,(829.5,"POGADAJMY",130,TXT,150),(832.0,"KTOTYJESTES.EU/ZAPISY",92,GL,130),(837.4,"15 MINUT, PRZEZ TELEFON",70,TXT,96),(839.5,"~za darmo",46,MUT,50))
pa(841.5,850.3,(842.0,"3 LUTEGO",130,GL,130),(842.9,"MĘSKA GRUPA ONLINE",92,TXT,130),(845.0,"~nie pijesz od co najmniej 30 dni",50,TXT,80),(849.3,"~link w opisie",46,MUT,50))
de(866.0,870.6,(868.0,"PRZESTAŃ LICZYĆ",290,GL,960,400,0))
EK=m(w(874.9))-.1
S.append(('e',EK,KONIEC))
S.sort(key=lambda x:x[1])
if __name__=='__main__':
    print(' | '.join(f'{t}→{a}{w_}' for t,a,w_ in dict.fromkeys(LOGW) if abs(a-t)>.12))
    print(len(cuts),'ciec; film',round(DUR/60,2),'min =',DUR,'; plansza o',TI,'koniec',KONIEC,'EK',EK,'ujec',len(UJ))
    for a,b in zip(S,S[1:]):
        if a[2]>b[1]+.001: print('NAKLADA',a[:3],b[:3])
    for x in S:
        L=x[4] if x[0]=='s' else [l[0] for l in x[3]] if x[0] in 'pdc' else []
        print(x[0],round(x[1],2),round(x[2]-x[1],1),x[3] if x[0] in 'sb' else (x[3][0][1] if x[0] in 'pdc' else ''),[round(float(c),1) for c in L], 'UWAGA' if L and (max(L)>x[2]-x[1]-.7 or min(L)<-.3) else '')
