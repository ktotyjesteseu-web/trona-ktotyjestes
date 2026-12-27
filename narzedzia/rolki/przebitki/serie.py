import sys; NMX=sys.argv[1]; sys.argv=[sys.argv[0]]+sys.argv[2:]
from sceny import *; import silnik, os, difflib, re
F='F'
REEL={
'potkniecie':(16.55,["NAPIŁEŚ SIĘ?","JESZCZE NIC NIE PRZEPADŁO"],[(0,F),(2.2,kalendarz()),(3.88,F),(5.28,mysl([("„I TAK JUŻ",5.5),("WSZYSTKO",5.8),("ZEPSUŁEM”",6.1)])),(8.62,domino),(13.85,F),(14.62,teraz(15.44))],["CO CI POMAGA","ZATRZYMAĆ SIĘ?"]),
'postanowienie':(21.16,["„RZUCAM PICIE”","TO JESZCZE NIE PLAN"],[(0,F),(2.4,kartka([("Rzucam picie",2.45,.7)])),(3.36,dobutelki),(6.2,F),(6.98,nieplan(7.15,8.5)),(9.32,gora),(13.34,F),(15.7,licznik),(17.32,kartka([("po co?",17.4,.7),("dla siebie",18.95,.9)],True))],["A JAKI JEST","TWÓJ POWÓD?"]),
'rodzina':(19.52,["TY SIĘ ZMIENIASZ.","RODZINA TEGO NIE WIDZI"],[(0,F),(2.84,rodzina),(6.15,cien),(8.64,etykiety([("TEN SAM",330,620,-.12,9.5),("ZNOWU",760,760,.1,9.85),("JAK ZAWSZE",400,960,.06,10.3)])),(11.55,F),(13.74,etykiety([("ZAWSZE ZAWALA",540,770,-.07,14.3)])),(15.88,etykiety([("ZAWSZE ZAWALA",540,770,-.07,0),("NIE UFAĆ",560,960,.08,17.4)]))],["ZNASZ TO","ZE SWOJEGO DOMU?"]),
'wstyd':(15.85,["NIE MÓW TEGO","OSOBIE, KTÓRA PIJE"],[(0,F),(3.2,boli),(5.15,przelacznik(5.7,"GŁÓD")),(7.2,karmi("WSTYD",130)),(9.4,kurczy),(11.22,wir(["CO ZE MNĄ?","WSTYD MI","ZNOWU TO","JESTEM GORSZY"]))],["CO POWIESZ","ZAMIAST TEGO?"]),
'samotnosc':(20.6,["„ONI MOGĄ PIĆ.","CZEMU JA NIE?”"],[(0,F),(1.84,impreza),(4.82,samotny),(8.52,F),(10.86,przelacznik(11.1)),(13.72,samotny),(17.08,F)],["ZNASZ","TO UCZUCIE?"]),
'zapozno':(19.69,["MYŚLISZ, ŻE JUŻ","ZA PÓŹNO NA ZMIANĘ?"],[(0,F),(1.12,zegar(("ZA PÓŹNO",1.5))),(4.64,ogien),(8.1,F),(9.66,slonce()),(11.94,F),(14.0,slonce(1))],["OD CZEGO","ZACZNIESZ DZIŚ?"]),
'nuda':(12.99,["NUDZISZ SIĘ?","UWAŻAJ NA TĘ MYŚL"],[(0,F),(1.98,zegar()),(4.0,przelacznik(4.5)),(6.7,F),(9.42,kusi)],["CO ROBISZ,","GDY SIĘ NUDZISZ?"]),
'kontrola':(17.38,["MYŚLISZ „TERAZ DAM RADĘ”?","UWAŻAJ"],[(0,F),(1.7,mechanizm),(7.62,F),(9.02,szczyt),(13.85,piwa),(16.05,inni)],["KTÓRĄ MYŚL","ZNASZ NAJLEPIEJ?"]),
'chcesz':(18.07,["NIE CHODZI O TO,","CZY WYPIJESZ"],[(0,F),(1.88,wybor),(3.0,magnes),(5.75,F),(10.42,ogrom),(14.46,F)],["TRUDNO CI?","NAPISZ JEDNO SŁOWO"]),
'wstac':(15.48,["POTKNĄŁEŚ SIĘ?","OBEJRZYJ DO KOŃCA"],[(0,F),(.9,wstaje(1.55,2.9)),(4.34,razem([0,6.1,6.8,7.9,8.6])),(10.18,F),(11.6,slonce(3))],["NIE JESTEŚ SAM.","NIE JESTEŚ SAMA."]),
}
import dlugie, plansza as PL
LONG=NMX in dlugie.D
if LONG:
    _f,_z,_t,HOOK,_seg,PLK=dlugie.D[NMX]; K[NMX]=(NMX,_f,_z,HOOK,_t); silnik.KADR.update(dlugie.CR)
else: END,HOOK,SEG,KON=REEL[NMX]; DUR=END+2.1; PLK=None
if not os.path.exists(f'{NMX}-czysty.mov'): tnij(NMX)
def slowa():
    p=f'{NMX}-slowa.json'
    if os.path.exists(p): return json.load(open(p))
    from faster_whisper import WhisperModel
    raw=np.frombuffer(subprocess.check_output(["ffmpeg","-loglevel","error","-i",f"{NMX}-czysty.mov","-ac","1","-ar","16000","-f","f32le","-"]),np.float32); C=K[NMX][4].split(); nm=silnik._n['norm']; a=[nm(x) for x in C]; best=[]
    M=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
    for kw in ({"condition_on_previous_text":False},{"initial_prompt":K[NMX][4]}):
        w=[(x.word,x.start,x.end) for s in M.transcribe(raw,language="pl",word_timestamps=True,**kw)[0] for x in s.words]; bl=difflib.SequenceMatcher(None,a,[nm(x[0]) for x in w],autojunk=False).get_matching_blocks()
        T=[None]*len(C)
        for b in bl:
            for q in range(b.size): T[b.a+q]=w[b.b+q][1]
        if sum(x is not None for x in T)>sum(x is not None for x in best): best=T
    T=best; ok=sum(x is not None for x in T); T[0]=0. if T[0] is None else T[0]; e=len(raw)/16000; i=0
    while i<len(T):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None: j+=1
            n=T[j] if j<len(T) else e; s=T[i-1]
            for q in range(i,j): T[q]=s+(n-s)*(q-i+1)/(j-i+1)
            i=j
        else: i+=1
    print(NMX,'slowa',ok,'/',len(C)); json.dump([C,T],open(p,'w'),ensure_ascii=False); return [C,T]
import json
C,TT=slowa()
if LONG:
    _N=[silnik._n['norm'](x) for x in C]
    def tm(fr,od=0):
        q=[silnik._n['norm'](x) for x in fr.split()]
        for i in range(od,len(_N)-len(q)+1):
            if _N[i:i+len(q)]==q: return max(TT[i]-.04,0)
        raise ValueError(fr)
    END=int(cv2.VideoCapture(f'{NMX}-czysty.mov').get(7))/FPS; DUR=END+3.0
    SEG=[]; 
    for fr,sc in _seg:
        t0=0 if fr==0 else tm(fr); assert not SEG or t0>SEG[-1][0]+.3,(fr,t0,SEG[-1][0]); SEG.append((t0,F if sc==F else sc(tm)))
CAP=[]; g=[]
for i,w in enumerate(C):
    g.append(i); kon=re.search(r"[.,?!:]$",w); nx=len(" ".join(C[k] for k in g+[i+1])) if i+1<len(C) else 99
    if kon or len(g)==3 or nx>19:
        q=[re.sub(r"[.,:„”]","",C[k]).upper() for k in g]; CAP.append((TT[g[0]]-.03 if CAP else 0,[(a,TT[k] if CAP or k else 0) for a,k in zip(q,g)],max(q,key=len))); g=[]
CAP.append((END,[],""))
SWK=K[NMX][1] in (SW,dlugie.DE); T=Twarz(NMX); ST=[s for s,_ in SEG]+[END]; CUTS=ST[1:]
def hak(c,L,y=300,col=(TXT,GL)):
    for i,l in enumerate(L): font(c,"Anton",112); s=min(112,112*960/tw(c,l,1)); tx(c,l,W/2,y+i*128,s,col[i])
def koncowka(t,u):
    f=tlo('w',0)
    def d(c):
        q=eo(u,0,.28); c.translate(0,30*(1-q)); L=KON; [tx(c,l,W/2,600+i*165,150,(TXT,GL)[i],q,0,940) for i,l in enumerate(L)]
        p=eo(u,.3,.6); rr(c,240,900,600,124,62); c.set_source_rgba(*GL,p); c.fill(); font(c,"Source Sans 3",54,True); c.set_source_rgba(.06,.06,.06,p); text(c,"Napisz w komentarzu" if NMX!='wstac' else "Wyślij to komuś",W/2,981); p=eo(u,.55,.85); font(c,"Source Sans 3",46); c.set_source_rgba(*MUT,p); text(c,"Bezpłatna rozmowa: ktotyjestes.eu",W/2,1120)
    f.add(d,30,.4); return f.im
def frame(i):
    t=i/FPS; TW=False
    if t>=END and LONG: return PL.plansza(PLK,t-END,i)
    if t>=END: im=koncowka(t,t-END)
    else:
        k=max(j for j in range(len(SEG)) if ST[j]<=t+1e-6); u=t-ST[k]; d=ST[k+1]-ST[k]
        TW=SWK and SEG[k][1]==F
        if SEG[k][1]==F: z=(1.0 if k%2==0 else 1.08)+.022*min(u,3); f=Fr(twarz(T,i,z,dy=-150 if SWK else 0)); f.over(lambda c: hak(c,HOOK)); im=f.im
        else: im=SEG[k][1](t,u,d)
    im=ruch(im,t,CUTS); f=Fr(im)
    def d(c): napis(c,t,CAP,1490 if TW else 1420); font(c,"Source Sans 3",34,True); c.set_source_rgba(1,1,1,.75); text(c,"KTO TY JESTEŚ?",W/2,150,3)
    f.over(d); return koniec(f.im,i)
def arkusz():
    B=[]
    for k in range(len(SEG)): 
        d=ST[k+1]-ST[k]; B+=[ST[k]+d*.5] if SEG[k][1]==F else [ST[k]+d*.35,ST[k]+d*.88]
    L=[cv2.resize(frame(int(a*FPS)),(270,480),interpolation=cv2.INTER_AREA) for a in B+[END+1.5]]; return (lambda Q: cv2.vconcat([cv2.hconcat((Q[k:k+14]+[Q[0]*0]*14)[:14]) for k in range(0,len(Q),14)]))(L)
if __name__=='__main__':
    if sys.argv[1]=='still': cv2.imwrite(f'ark-{NMX}.jpg',arkusz())
    elif sys.argv[1]=='czesc': czesc(NMX,frame,*map(int,sys.argv[2:5]))
    else:
        w=szum(.38,500,5000,.07); dzwiek(NMX,DUR,[(c-.16,w) for c in CUTS]+[(ST[k]+.02,uderz(.26)) for k in range(1,len(SEG)) if SEG[k][1]!=F]+[(END+.3,pyk(.05,1100))],m0=(len(NMX)%4)*3)
        render(NMX,frame,DUR)
