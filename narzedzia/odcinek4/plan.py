import json,numpy as np
from sc4 import GL,TXT,RED,MUT
F=30; on=np.load('on.npy'); n=len(on)
WD=[(a,b,w.strip()) for s in json.load(open('tr.json')) for a,b,w in s['w']]
WD.sort(); LOGW=[]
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
POC,KON=184.62,986.15
TEMAT=[202.5,232.4,255.2,285.1,306.2,342.4,355.7,394.1,424.7,456.3,478.7,485.6,497.2,523.2,546.4,558.5,571.6,580.1,591.9,617.9,661.7,710.8,746.2,766.9,780.7,802.7,817.4,836.5,864.8,874.3,900.8,913.6,927.0,939.6,961.7,974.7]
PAUZY=[(263.5,1.2),(340.9,1.1),(436.6,1.0),(541.6,1.1),(555.2,1.2),(557.9,.9),(854.5,1.7),(952.1,.8),(956.0,1.3),(961.2,1.1),(973.8,.9)]
CHR=[(231.45,232.1),(338.5,338.95),(452.1,452.5),(579.55,580.0),(769.9,770.35),(854.35,854.85)]
cuts=[]
for a,b in CIS:
    if b<=POC or a>=KON: continue
    a=max(a,POC); b=min(b,KON)
    pw=[x for x in WD if x[1]<=a+.45 and x[0]<a]; kon=bool(pw) and pw[-1][2][-1:] in '.?!'
    cel=.80 if any(abs(b-t)<.6 for t in TEMAT) else .48 if kon else .32
    if a>939: cel=max(cel,.70 if kon else .45)
    for p,c in PAUZY:
        if a-.5<=p<=b+.3: cel=c
    d=b-a
    hz=[c for c in CHR if c[0]<b and c[1]>a]
    if b>=KON-.01: cuts.append((a+.25,KON)); continue
    if hz and d>.45: L=min(cel*.45,max(.06,hz[0][0]-a-.02)); cuts.append((a+L,max(b-(cel-L),min(b-.05,hz[-1][1])))); continue
    if d>cel+.14: L=cel*.45; cuts.append((a+L,b-(cel-L)))
cuts=sorted((round(a*F)/F,round(b*F)/F) for a,b in cuts)
keep=[];t=round(POC*F)/F
for a,b in cuts:
    if a>t: keep.append((t,a))
    t=max(t,b)
keep=[x for x in keep+[(t,KON)] if x[1]-x[0]>.08]
HOOK=round((w(223.0)-.12)*F)/F; INTRO,OUTRO=3.6,14.0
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
def kom(a,b,ws,sub): ws=[(ws[0][0],ws[0][1][0].upper()+ws[0][1][1:])]+ws[1:]; a_=m(w(a))-.15; S.append(('c',a_,m(b),[(W_(t)-.1-a_,x) for t,x in ws],sub))
def WN(a,b): return [(x[0],x[2]) for x in WD if a<=x[0]<b]
L1,R1=(795,640,1),(1125,640,-1)
# --- zaczepka
sc('zamek',184.8,194.95,185.5,187.3,191.1)
sc('pokoj',195.2,201.9,197.5,199.8)
de(202.5,208.0,(203.9,"PIJE",400,RED,*L1),(206.1,"NIE SZANUJE",330,GL,*R1))
pa(208.4,222.1,(210.5,"POMAGASZ JEMU",100,TXT,130),(212.0,"CZY JEGO PICIU?",100,GL,150),(213.7,"GOTOWE ZDANIA",84,TXT,130),(217.0,"JEDNO BADANIE",84,TXT,60))
# --- kim jestem, zasada
ps(223.1,229.0,"MAREK ŚRODZIŃSKI","byłem po drugiej stronie tych drzwi")
pa(234.6,245.3,(235.8,"BIJE, POPYCHA, GROZI",92,TXT,130),(240.0,"TO JEST PRZEMOC",104,RED,150),(243.6,"DZWOŃ 112",160,RED,100),kol=RED)
de(263.8,266.5,(263.9,"DLACZEGO?",330,MUT,*L1),(265.8,"ZA CO?",400,GL,*R1))
sc('rachunek',266.9,284.3,267.6,270.4,273.3,279.0)
# --- Krystyna
sc('krystyna',294.0,305.6,294.2,296.6,300.4,302.3,304.2)
sc('cicho',306.2,318.3,306.4,308.4,312.3,316.0)
kom(324.42,328.7,WN(324.4,328.6),"kiedy nie daje, słyszy")
de(335.3,341.0,(336.0,"PRZEPRASZA",330,GL,*L1),(338.9,"ZA TO?",400,RED,*R1))
pa(346.6,353.0,(348.6,"„JAK MU NIE DAM,",100,TXT,116),(351.0,"STANIE SIĘ",100,RED,116),(351.6,"COŚ GORSZEGO”",100,RED,60))
# --- druga strona
sc('serce',358.8,371.6,362.0,366.5)
de(373.9,377.7,(376.4,"TO HAŁAS",430,RED,960,440,0))
de(382.1,387.0,(382.3,"„MAM PROBLEM”",330,TXT,960,410,0))
# --- zasady
sc('codruga',399.3,406.1,401.3,402.6)
de(410.6,416.6,(411.5,"NIE ADRES",330,MUT,*L1),(414.0,"ZASADY",430,GL,*R1))
# --- skutki
sc('skutki',431.0,456.1,437.4,439.4,440.6,442.3,444.3,445.4,449.3,452.7,454.0)
pa(457.4,468.6,(457.6,"DO PORADNI, RAZEM",92,TXT,130),(459.3,"OBIAD, GDY TRZEŹWY",92,TXT,130),(464.2,"„DOBRZE MI SIĘ",92,GL,106),(465.1,"Z TOBĄ ROZMAWIAŁO”",92,GL,60))
de(469.2,477.0,(472.2,"KARMI SYNA",330,GL,*L1),(474.8,"KARMI PICIE",330,RED,*R1))
S.append(('k',W_(480.5)-.2,m(484.6)))
# --- badanie
pa(487.9,496.6,(491.0,"„WYRZUĆ GO”",120,TXT,70),(492.3,"~musi sięgnąć dna",50,MUT,160),(494.0,"„NIC NIE ZROBISZ”",120,TXT,70),(495.2,"~dopóki sam nie zechce",50,MUT,50))
sc('rodziny',497.2,511.2,498.4,501.5,504.4)
sc('grupa1',511.6,522.9,521.3)
pa(526.9,537.0,(527.3,"NIE OSŁANIAĆ SKUTKÓW",84,TXT,124),(529.7,"NAGRADZAĆ TRZEŹWE CHWILE",84,TXT,124),(531.9,"ZADBAĆ O SIEBIE",84,GL,124),(534.0,"ZAPROSIĆ W JEDNYM ZDANIU",84,TXT,60))
sc('grupy',537.5,545.9,539.0)
de(550.4,557.5,(551.7,"RODZIC",400,GL,*L1),(556.6,"CZYLI TY",330,TXT,*R1))
pa(558.5,564.1,(558.8,"JEDNO BADANIE,",104,TXT,120),(559.9,"NIE OBIETNICA",104,GL,60))
# --- 4 kroki
de(574.2,579.5,(574.3,"4 KROKI",400,TXT,*L1),(578.5,"DZIŚ: JEDEN",330,GL,*R1))
pa(580.1,591.3,(581.7,"1. ANI ZŁOTÓWKI",112,GL,128),(582.3,"DO RĘKI",112,GL,150),(583.9,"JEDZENIE, BILET: TAK",76,TXT,110),(587.5,"GOTÓWKA, PRZELEWY,",76,RED,90),(589.3,"DŁUGI: NIE",76,RED,60))
sc('licz',591.9,602.1,592.9,595.5,598.9)
kom(604.3,608.8,WN(604.2,608.7),"zdanie, które mówisz")
pa(617.9,621.3,(618.0,"2. ROZMOWA",130,GL,150),(619.3,"TYLKO NA TRZEŹWO",112,TXT,60))
sc('automat',621.4,631.5,624.9,627.5,628.4,629.2)
kom(634.6,637.1,WN(634.6,637.1),"gdy jest pijany")
pa(642.2,651.5,(642.8,"„JESTEŚ PIJAKIEM”",92,RED,66),(643.3,"~z tym będzie walczył",46,MUT,150),(645.8,"„WCZORAJ",112,GL,128),(646.3,"SIĘ O CIEBIE BAŁAM”",92,GL,130),(650.2,"„NIE CHCĘ TAK ŻYĆ”",92,TXT,60))
pa(661.7,666.3,(661.9,"3. JEDNA ZASADA",112,GL,150),(664.6,"JEDNA, NIE DZIESIĘĆ",84,TXT,60))
sc('grozby',669.4,678.3,669.9,672.2,676.2)
kom(681.9,688.2,WN(681.9,688.1),"zasada, którą utrzymasz")
de(690.2,694.3,(690.6,"NIE ON",330,MUT,*L1),(692.9,"ZROBISZ TY",330,GL,*R1))
pa(699.0,709.7,(700.0,"NAJPIERW GORZEJ",112,RED,140),(701.1,"~trzaśnie drzwiami",54,MUT,66),(702.8,"~nie odezwie się tydzień",54,MUT,140),(708.2,"ZAUWAŻYŁ ZASADĘ",112,GL,60))
pa(711.0,717.3,(712.2,"4. ZAPROSZENIE",130,GL,60))
sc('uchylone',717.8,726.9,721.4,723.0,724.2)
kom(728.3,735.9,WN(728.3,735.9),"jedno zdanie")
pa(737.0,745.7,(737.2,"NUMER NA KARTCE",104,TXT,140),(741.0,"PORADNIA UZALEŻNIEŃ",84,TXT,118),(743.3,"BEZPŁATNIE",104,GL,118),(744.3,"BEZ SKIEROWANIA",104,GL,60))
pa(749.3,765.8,(750.2,"PIJE DUŻO, CODZIENNIE?",84,TXT,126),(753.9,"NIE ZMUSZAJ Z DNIA NA DZIEŃ",84,RED,126),(761.0,"NAJPIERW LEKARZ",104,GL,126),(763.0,"DRGAWKI, MAJACZENIE: 112",84,RED,60),kol=RED)
# --- strach
sc('kapcie',771.5,779.7,771.9,777.4)
sc('nakaz',780.7,802.2,790.9,792.4,795.2,799.3)
pa(802.7,811.5,(803.2,"NIEBIESKA LINIA",104,TXT,150),(805.1,"800 120 002",150,GL,112),(808.7,"BEZPŁATNA",84,TXT,60))
de(813.9,816.7,(815.2,"DALEJ NIE",430,GL,960,440,0))
pa(820.8,835.0,(821.0,"NIE ZGADUJ, CZY TO SZANTAŻ",84,TXT,120),(824.1,"NIE PŁAĆ ZA TO",104,RED,160),(826.3,"DZWOŃ 112",160,RED,80),(828.5,"~telefon wsparcia: 116 123",50,MUT,50),kol=RED)
# --- razem
sc('lubisz',842.6,853.7,847.3,848.2,849.2,850.4,851.3)
pa(855.6,863.9,(856.2,"NAPISZ W KOMENTARZU",92,TXT,130),(861.5,"I ZRÓB TO",130,GL,106),(862.5,"W TYM TYGODNIU",92,GL,60))
# --- wsparcie
sc('wesprzyj',883.8,895.1,888.1,891.0,893.7)
pa(904.3,913.3,(904.6,"WYŚLIJ TEN FILM",104,TXT,126),(906.0,"JEDNEJ OSOBIE",104,GL,60))
sc('poradnik',913.7,926.5,920.0,925.1)
pa(928.9,938.7,(929.3,"POGADAJMY",130,TXT,150),(930.0,"KTOTYJESTES.EU/ZAPISY",92,GL,130),(935.5,"15 MINUT, PRZEZ TELEFON",70,TXT,96),(937.4,"~za darmo",46,MUT,50))
# --- koniec
de(950.0,956.1,(951.0,"KTO GO KOCHA",330,GL,*L1),(954.0,"KOGO OSZUKA",330,RED,*R1))
sc('zamek2',961.8,964.95,962.2)
sc('ranek',965.1,973.4,968.6,970.0)
EK=m(w(979.9))-.1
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
