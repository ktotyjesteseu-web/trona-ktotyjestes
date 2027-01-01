"""python3 rolki.py NAZWA still|render – pionowe rolki z odcinka benzo"""
import sys,os,json; NM=sys.argv[1]; ARG=sys.argv[2:]; sys.argv=[sys.argv[0]]+ARG
sys.path.insert(0,'/home/claude/dni30'); sys.path.insert(0,'/home/claude/tt/v2'); os.chdir('/home/claude/dni30')
from silnik import *; import silnik, plansza as PL
PL.TYT['XA']="30 dni bez alkoholu to pułapka"
sin,cos,pi=math.sin,math.cos,math.pi
_sv=dict(vars(silnik.R))
import plan as PN, sc3 as S3; vars(silnik.R).update(_sv); WD=PN.WD; on=PN.on; INK=(.06,.05,.045)
POP={'zły.':'–','kolędarzu,':'kalendarzu,','Nie picie?':'niepicie?','przestaje':'przestaję','14':'czternastej','.20.':'dwadzieścia','gódź':'kłóć','Styczenc':'styczeń'}
def P(c,col=GL,a=1.,lw=7): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col,a); c.set_line_width(lw); c.new_path()
def rr(c,x,y,w,h,r=18): c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def tx(c,s,x,y,sz,col=GL,a=1.,mx=960,fo="Anton",b=False):
    if a<=0: return
    font(c,fo,sz,b); w=tw(c,s,1)
    if w>mx: font(c,fo,sz*mx/w,b)
    c.set_source_rgba(*col,a); text(c,s,x,y,1)
def wj(c,s,x,y,sz,col,p,**k): tx(c,s,x,y+(1-p)*26,sz,col,p,**k)
def tlo(k=WARM,pod=.55):
    f=Fr(cv2.add(BASE,k))
    if pod: f.add(lambda c:(c.rectangle(0,FL,W,3),c.set_source_rgba(*GOLD,pod),c.fill()),20,.6)
    return f
# ---- sceny pionowe
sm=lambda c,s,x,y,sz=46,col=MUT,p=1,mx=980: wj(c,s,x,y,sz,col,p,fo="Source Sans 3",b=True,mx=mx)
PAP=(.95,.92,.84); CZ=(.80,.20,.14)
def kartka(u,d,C):
    f=tlo(WARM,0); z=ss(u,.1,2.6); n=int(z*26); b=C[0]; k=ss(u,b-.05,b+.12); X,Y=540,760
    def t(c):
        rr(c,X-370,Y-420,740,860,30); c.set_source_rgba(*PAP,1); c.fill(); rr(c,X-370,Y-420,740,170,30); c.set_source_rgba(*CZ,1); c.fill(); c.rectangle(X-370,Y-290,740,40); c.fill(); g=z>=1
        tx(c,"STYCZEŃ 2020" if g else str(2027-int(z*7.01)),X,Y-298,96,TXT,1); tx(c,"13" if g else str(1+(n*7)%28),X,Y+190,470,INK,1)
        for i in (-1,1): c.new_path(); c.arc(X+i*220,Y-420,24,0,7); c.set_source_rgba(*INK,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(8); c.stroke()
        if not g: fr=(z*26)%1; c.save(); c.translate(0,620*fr*fr); rr(c,X-370,Y-250,740,690,24); c.set_source_rgba(.98,.95,.88,.9*(1-fr)); c.fill(); c.restore()
        tx(c,"?",X,Y+380,170,CZ,eo(u,2.7,3)*(1-k)*(.6+.4*sin(u*4))); tx(c,"PONIEDZIAŁEK",X,Y+370,140,CZ,k,mx=680)
    f.add(t,30,.3); im=f.im
    if k>0: q=1+.06*(1-ss(u,b,b+.5)); im=cv2.warpAffine(im,np.float32([[q,0,540*(1-q)],[0,q,760*(1-q)]]),(W,H))
    return im
def spada(u,d,C):
    """wszystko laduje na poniedzialku"""
    f=tlo(WARM,0); K=[("DIETA",C[0]),("SIŁOWNIA",C[1]),("NIEPICIE",C[2])]; dn=["PN","WT","ŚR","CZ","PT","SB","ND"]
    def t(c):
        for i in range(7):
            p=eo(u,i*.03,.25+i*.03); w=330 if i==0 else 100; x=60 if i==0 else 60+330+10+(i-1)*107; rr(c,x,420,w,820,18); c.set_source_rgba(*(GL if i==0 else MUT),(.16 if i==0 else .09)*p); c.fill(); tx(c,dn[i] if i else "PONIEDZIAŁEK",x+w/2,490,56,GL if i==0 else MUT,p,mx=w-24)
        for i,(s_,a) in enumerate(K):
            q=cl((u-a)/.3)
            if q>0: y=lerp(-150,1100-i*150,q*q); rr(c,75,y,300,130,16); c.set_source_rgba(*(RED if i==2 else GL),1); c.fill(); tx(c,s_,225,y+92,84,INK,1,mx=270)
        wj(c,"OD PONIEDZIAŁKU",W/2,330,150,TXT,eo(u,C[0]+.5,C[0]+.8))
    f.add(t,26,.35); return f.im
def skok(u,d,C):
    f=tlo(WARM,0); N_=["OD PONIEDZIAŁKU","OD PIERWSZEGO","OD NOWEGO ROKU"]; T_=[0,C[0],C[1]]
    def t(c):
        for i in range(3):
            p=eo(u,T_[i],T_[i]+.3); y=420+i*310
            if p<=0: continue
            rr(c,110,y,860,230,26); c.set_source_rgba(*(GL if i==2 else MUT),.15*p); c.fill_preserve(); c.set_source_rgba(*GL,.8*p); c.set_line_width(6); c.stroke(); tx(c,N_[i],W/2,y+160,140,GL if i==2 else TXT,p,mx=780)
            if i<2: S3.iks(c,W/2,y+115,90,cl((u-T_[i+1]+.6)/.4),RED,20)
    f.add(t,26,.35); return f.im
def czwartek(u,d,C):
    f=tlo(WARM,0); L=["CZWARTEK","PIĄTEK","SOBOTA","NIEDZIELA"]
    def t(c):
        for i in range(4):
            p=eo(u,.05+i*.05,.35+i*.05); q=eo(u,C[0]+i*.2,C[0]+.25+i*.2); y=430+i*175; rr(c,110,y,860,155,20); c.set_source_rgba(*RED,(.10+.14*q)*p); c.fill_preserve(); c.set_source_rgba(*RED,(.25+.6*q)*p); c.set_line_width(5); c.stroke(); tx(c,L[i],430,y+112,100,TXT,p,mx=520)
            if q>0: S3.butelka(c,860,y+146,138*(.8+.2*q),RED,q,.8)
        p=eo(u,.3,.6); rr(c,110,1130,860,120,20); c.set_source_rgba(*GL,.2*p); c.fill(); tx(c,"PONIEDZIAŁEK: NIE PIJĘ",W/2,1216,80,GL,p,mx=800)
        wj(c,"4 DNI POZWOLENIA",W/2,340,150,RED,eo(u,C[1],C[1]+.3))
    f.add(t,26,.35); return f.im
def apka(u,d,C):
    f=tlo(WARM,0); v=0;la=0;X=540
    for t_,n in zip(C[:4],(21,22,23,30)):
        if u>=t_: v=n;la=t_
    q=ss(u,C[4],C[4]+.3)
    def t(c):
        p=eo(u,.05,.4); rr(c,X-290,300,580,960,70); c.set_source_rgba(.07,.065,.06,p); c.fill_preserve(); c.set_source_rgba(*GL,p); c.set_line_width(10); c.stroke(); tx(c,"BEZ ALKOHOLU",X,425,66,MUT,p); z=v/30 if v else .62
        P(c,MUT,.25*p,30); c.arc(X,700,205,0,7); c.stroke(); P(c,GL,p,30); c.arc(X,700,205,-pi/2,-pi/2+2*pi*z); c.stroke()
        if v: tx(c,str(v),X,775,220*(1+.25*max(0,1-(u-la)/.25)),GL,1); sm(c,"dni",X,845,54)
        for i in range(30):
            x=X-207+(i%10)*46; y=985+(i//10)*48; g=i<(v or 18); rr(c,x-16,y-16,32,32,7); c.set_source_rgba(*(GL if g else MUT),(.95 if g else .2)*p); c.fill()
        if q>0: rr(c,X-210,1130,420,100,50); c.set_source_rgba(*GL,q); c.fill(); tx(c,"KONIEC",X,1206,76,INK,q)
    f.add(t,28,.4); return f.im
def kara(u,d,C):
    f=tlo(WARM,0); a,b=C[0]-.2,C[1]-.2
    def t(c):
        p=eo(u,a,a+.35); rr(c,80,300,920,410,24); c.set_source_rgba(*MUT,.08); c.fill(); tx(c,"BEZ ALKOHOLU",W/2,400,80,TXT,eo(u,.05,.3)); wj(c,"KARA",W/2,640,250,RED,p); P(c,MUT,.95*p,15)
        for i in range(10): x=125+i*92; c.move_to(x,300); c.line_to(x,lerp(300,710,p)); c.stroke()
        q=eo(u,b,b+.4)
        if q>0:
            for i in range(14): an=i*pi/7+u*.2; c.move_to(W/2,1000); c.line_to(W/2+460*cos(an-.09),1000+300*sin(an-.09)); c.line_to(W/2+460*cos(an+.09),1000+300*sin(an+.09)); c.close_path(); c.set_source_rgba(1,.75,.2,.13*q); c.fill()
            S3.butelka(c,250,1230,430,GL,q,.8); wj(c,"ALKOHOL",660,900,90,TXT,q); wj(c,"NAGRODA",660,1110,190,GL,q,mx=560)
    f.add(t,26,.35); return f.im
def dymek(c,x,y,w,h,col,a,lewo=True,p=1):
    rr(c,x,y,w,h,36); c.set_source_rgba(*col,a*p); c.fill(); c.new_path(); xx=x+70 if lewo else x+w-70; c.move_to(xx,y+h-2); c.line_to(xx+(-40 if lewo else 40),y+h+46); c.line_to(xx+(60 if lewo else -60),y+h-2); c.close_path(); c.fill()
def rozmowa(u,d,C):
    """C: nie mow, ciesze, luty"""
    f=tlo(WARM,0); a,b,e=C
    def t(c):
        p=eo(u,a-.1,a+.25); dymek(c,80,330,860,190,RED,.9,False,p*(1-.55*ss(u,b-.2,b+.2))); tx(c,"„I TAK WRÓCISZ DO PICIA”",510,455,92,TXT,p,mx=790); S3.iks(c,510,425,120,cl((u-a-.9)/.4),(1,.85,.8),16)
        q=eo(u,b-.1,b+.25); dymek(c,140,615,860,310,GL,1,False,q); tx(c,"„CIESZĘ SIĘ,",570,738,108,INK,q,mx=780); tx(c,"ŻE NIE PIŁEŚ”",570,888,108,INK,q,mx=780)
        g=eo(u,e-.1,e+.25); dymek(c,140,1010,860,250,GL,1,False,g); tx(c,"„JAKI MASZ PLAN",570,1115,98,INK,g,mx=780); tx(c,"NA LUTY?”",570,1230,98,INK,g,mx=780)
    f.add(t,24,.3); return f.im
def odp(u,d,C):
    f=tlo(WARM,0)
    def t(c):
        for i,(l1,l2,col,ti) in enumerate((("PLAN","TO DOBRY ZNAK",GL,C[0]),("ZŁOŚĆ","TO TEŻ ODPOWIEDŹ",RED,C[1]))): p=eo(u,ti-.1,ti+.25); y=330+i*470; rr(c,80,y,920,420,32); c.set_source_rgba(*col,.14*p); c.fill_preserve(); c.set_source_rgba(*col,.9*p); c.set_line_width(7); c.stroke(); tx(c,l1,W/2,y+235,240,col,p); tx(c,l2,W/2,y+360,92,TXT,eo(u,ti+.6,ti+.9),mx=840)
    f.add(t,26,.35); return f.im
F='F'
R_={
'z1':([(743.1,747.3),(753.2,758.95),(760.75,765.95),(786.3,789.5),(793.6,802.0),(820.1,825.5)],["7 LAT BEZ ALKOHOLU","JAKI TO BYŁ DZIEŃ?"],[(0,F),(753.3,kartka,758.4),(760.8,F)]),
'z2':([(128.7,134.9),(140.7,146.7),(160.3,180.1)],["ILE RAZY MÓWIŁEŚ","„OD PONIEDZIAŁKU”?"],[(0,F),(131.0,spada,128.9,131.0,132.6),(140.8,skok,142.4,145.4),(160.4,F),(169.6,czwartek,170.0,170.8),(171.5,F)]),
'z3':([(189.4,196.6),(205.8,217.5),(218.2,223.7),(227.05,227.75),(231.7,250.3)],["30 DNI BEZ ALKOHOLU","I PIWO W NAGRODĘ?"],[(0,F),(206.1,apka,209.1,210.0,210.9,212.6,215.6),(218.3,F),(234.9,kara,236.9,241.3),(244.3,F)]),
'z4':([(472.4,485.5),(486.7,510.8)],["„MIESIĄC NIE PIŁEM”","CO MU ODPOWIEDZIEĆ?"],[(0,F),(489.3,rozmowa,489.4,491.7,495.7),(498.0,F),(503.85,odp,504.0,507.6)]),
}
DEP={'z1':[(765.1,765.95,"INACZEJ?",GL),(788.2,789.5,"CÓRECZKA",GL),(796.0,799.9,"OD KACA|OD WSTYDU",RED),(800.8,802,"DO|KOGOŚ",GL),(823.9,825.5,"COŚ PO|DRUGIEJ STRONIE",GL)],
'z2':[(161.7,162.8,"DECYZJA?",GL),(163.2,165.1,"NIE. TO|POZWOLENIE",RED),(167.8,169.4,"DZIŚ JESZCZE|MOGĘ",RED),(173.2,175.8,"OD ŚRODY,|14:20?",TXT),(179.3,180.1,"NAPRAWDĘ|CHCE",GL)],
'z3':[(194.1,196.6,"DAM|RADĘ",GL),(219.2,220.6,"1|LUTEGO",TXT),(221.0,223.6,"PIWO W|NAGRODĘ",RED),(227.1,227.75,"NAGRODA",RED),(232.8,234.5,"2 RZECZY",GL),(244.4,245.6,"NIE|PRZESTAŁ",TXT),(246.2,250.3,"CZEKAŁ|NA PICIE",RED)],
'z4':[(482.1,483.1,"TO PRAWDA",TXT),(484.4,485.5,"A TY SIĘ|BOISZ",RED),(487.0,488.0,"NIE KŁÓĆ SIĘ|O STYCZEŃ",GL),(498.1,501.7,"POSŁUCHAJ|DO KOŃCA",GL)]}
ZAK,HOOK,PLAN=R_[NM]
def segm():
    o=[]
    for A,B in ZAK:
        i=int(A*100); s=i; e=int(B*100)
        while i<e:
            if not on[i]:
                j=i
                while j<e and not on[j]: j+=1
                if j-i>=34:
                    k=.13; o.append((s/100,i/100+k)); s=j-10
                i=j
            else: i+=1
        o.append((s/100,e/100))
    return [(round(a*FPS)/FPS,round(b*FPS)/FPS) for a,b in o if b-a>.12]
SG=segm(); MP=[];q=0.
for a,b in SG: MP.append((a,b,q)); q+=b-a
END=round(q*FPS)/FPS; DUR=END
def m(t):
    if t==0: return 0.
    for a,b,q in MP:
        if t<a: return q
        if t<=b: return q+t-a
    return END+50 if t>879 else END
PL_=[(m(p[0]),p[1],[m(x) for x in p[2:]]) for p in PLAN]; CUTS=[p[0] for p in PL_][1:]
if not os.path.exists(f'{NM}-czysty.mov'):
    fc="".join(f"[{i}:v]fps=30,scale=2880:1620:flags=lanczos,setsar=1[v{i}];[{i}:a]highpass=f=70,volume=19dB,afade=t=in:d=0.008,afade=t=out:st={b-a-.008:.3f}:d=0.008[a{i}];" for i,(a,b) in enumerate(SG))
    fc+="".join(f"[v{i}][a{i}]" for i in range(len(SG)))+f"concat=n={len(SG)}:v=1:a=1[v][a];[a]acompressor=threshold=-24dB:ratio=2.2:attack=12:release=180,loudnorm=I=-14:TP=-1.5:LRA=9[al];[v]hqdn3d=1.2:1:3:3[vv]"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*sum([["-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i","film.mov"] for a,b in SG],[]),"-filter_complex",fc,"-map","[vv]","-map","[al]","-c:v","libx264","-preset","veryfast","-crf","15","-g","15","-c:a","pcm_s16le","-ar","48000",f"{NM}-czysty.mov"],check=True)
T=Twarz(NM)
_k=open('kam.py').read().replace("W,H=1920,1080","W,H=1080,1920").replace("(('C',960),('R',1370),('L',560))","(('C',540),)").replace("H-H*s","H-1080*s").replace("M=np.float32([[s,0,ox],[0,s,oy]]); im=","M=np.float32([[s/1.5,0,ox],[0,s/1.5,oy]]); im=").replace("_bg(1380)","_bg(540)").replace("(Y-360)/540","(Y-760)/720").replace("np.arange(H)-820","np.arange(H)-1330"); KV={}; exec(_k,KV)
from czysc import czysc; import importlib
_wl=np.load('wall.npy'); _wr=np.array([167.,173.,181.])
def bal(f,src): g=_wr/np.array([np.interp(src*2,np.arange(len(_wl)),_wl[:,c]) for c in range(3)]); return cv2.LUT(f,(np.arange(256)[:,None]*g).clip(0,255).astype(np.uint8).reshape(256,1,3))
def czy(x,m):
    a=m[43:448,120:840]; b=cv2.resize(a,(960,540),interpolation=cv2.INTER_LINEAR); e=czysc(None,b); m=m.copy(); m[43:448,120:840]=cv2.min(a,cv2.resize(cv2.max(e,(b==e).astype(np.uint8)*255),(720,405),interpolation=cv2.INTER_AREA)); return m
def maski():
    import onnxruntime as o; so=o.SessionOptions(); so.intra_op_num_threads=2; S=o.InferenceSession('rvm.onnx',so); r=[np.zeros((1,1,1,1),np.float32)]*4; M=np.memmap(f'{NM}.msk',np.uint8,'w+',shape=(T.n,540,960)); hd=np.zeros((T.n,2)); last=None
    for i in range(T.n):
        t=i/FPS; k=max(j for j,p in enumerate(PL_) if p[0]<=t+1e-6); nx=PL_[k+1][0] if k+1<len(PL_) else 1e9
        if PL_[k][1]!=F and nx-t>.4: continue
        x=cv2.resize(T.get(i),(960,540),interpolation=cv2.INTER_AREA)[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255
        _,a,*r=S.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.5],np.float32)}); M[i]=(a[0,0]*255).round().astype(np.uint8)
        M[i]=czy(x,M[i]); q=M[i][:,180:780]>128; y=np.nonzero(q.sum(1)>24)[0]
        if len(y): last=((np.nonzero(q[y[0]:y[0]+70])[1].mean()+180)*2,y[0]*2)
        hd[i]=last or (980,190)
    ok=hd[:,0]>0; ix=np.arange(T.n); g=np.exp(-.5*(np.arange(-90,91)/34.)**2); g/=g.sum(); hd=np.stack([np.convolve(np.pad(np.interp(ix,ix[ok],hd[ok,j]),90,mode='edge'),g,'valid') for j in (0,1)],1); np.save(f'{NM}-hd.npy',hd); M.flush()
if not os.path.exists(f'{NM}-hd.npy'): maski()
MK=np.memmap(f'{NM}.msk',np.uint8,'r',shape=(T.n,540,960)); HD=np.load(f'{NM}-hd.npy')
# napisy ze slow
SL=[]
for a,b,w in WD:
    if any(A-.35<=a<B-.05 for A,B in ZAK):
        t=m(a); 
        for x,y,q in MP:
            if x-.35<a<x: t=q
        w=POP.get(w,w)
        if w in '–-': continue
        if w=='picie?' and SL and SL[-1][1]=='Nie': SL[-1]=(SL[-1][0],'Niepicie?',SL[-1][2]); continue
        if w=='by' and SL and SL[-1][1]=='jak': SL[-1]=(SL[-1][0],'jakby',SL[-1][2]); continue
        SL.append((t,w,a))
CAP=[];g=[]
KROT={'się','na','w','z','i','a','to','do','co','że','jak','o','po','za','ta','te','nie','ona','jest'}
for i,(t,w,a) in enumerate(SL):
    g.append((w,t)); nx=len(" ".join(x for x,_ in g))+1+(len(SL[i+1][1]) if i+1<len(SL) else 99)
    if w[-1] in '.,?!:' or len(g)==4 or nx>18 or (i+1<len(SL) and SL[i+1][0]-t>.9):
        ws=[(x.strip('.,:„”').upper(),y) for x,y in g]; hi=max(ws,key=lambda z:(z[0].lower() not in KROT,len(z[0])))[0]; CAP.append((g[0][1]-.04,ws,hi)); g=[]
CAP=[(max(a,0),b,c) for a,b,c in CAP]
def marek(t,i,k,t0,t1):
    ii=min(i,T.n-1); seg_=max(j for j,x in enumerate(MP) if x[2]<=t+1e-6); z=(1.66 if seg_%4<2 else 1.86)+.05*(t%8)/8; mood=0; dep=None; cm=.25
    H_=(t<2.6)
    def dr(c):
        if H_:
            for j_,l in enumerate(HOOK): wj(c,l,W/2,330+j_*150,140,TXT if j_==0 else (GL),1 if t0==0 else 0,mx=990)
        for a,b,s_,col in DEP[NM]:
            A,B=m(a),m(b)
            if A-.05<=t<B:
                L=s_.split('|'); e=min(1,(t-A+.05)/.12)*(1-ss(t,B-.18,B)); q=1+(1-cl((t-A+.05)/.3))**3*.2
                for j_,l in enumerate(L): c.save(); Y=(470 if len(L)==1 else 330+j_*225); c.translate(W/2,Y-70); c.scale(q,q); c.translate(-W/2,-(Y-70)); tx(c,l,W/2,Y,260 if len(L)==1 else 220,col if j_==len(L)-1 else TXT,e,mx=1000); c.restore()
    akt=H_ or any(m(a)-.05<=t<m(b) for a,b,_,_ in DEP[NM])
    if akt:
        cm=.6
        def dep(im): f=Fr(im); f.add(dr,28,.35); return f.im
    cx,top=HD[ii]; a_,b_,q_=MP[seg_]; f_=bal(T.get(ii),a_+t-q_); mk_=np.array(MK[ii]); return KV['komp'](f_,mk_,z,cx,top+112,540,620+112*z,ciem=cm,dep=dep,mood=mood)
def frame(i):
    t=i/FPS
    if t>=END: return PL.plansza('XA',t-END,i)
    k=max(j for j,p in enumerate(PL_) if p[0]<=t+1e-6); t0,s,C=PL_[k]; t1=PL_[k+1][0] if k+1<len(PL_) else END
    im=marek(t,i,k//2,t0,t1) if s==F else s(t-t0,t1-t0,[x-t0 for x in C]); im=ruch(im,t,CUTS); f=Fr(im)
    def d(c):
        napis(c,t,CAP,1475)
        if s!=F or not any(m(a)-.05<=t<m(b) for a,b,_,_ in DEP[NM]): font(c,"Source Sans 3",34,True); c.set_source_rgba(1,1,1,.75); text(c,"KTO TY JESTEŚ?",W/2,150,3)
        rr(c,W/2-390,1560,780,64,14); c.set_source_rgba(.03,.03,.03,.72); c.fill(); tx(c,"Pijesz dużo i codziennie? Nie odstawiaj sam.",W/2,1604,38,TXT,.95,fo="Source Sans 3",b=True)
    f.over(d); return koniec(f.im,i)
DUR=END+3.0
if __name__=='__main__':
    if ARG[0]=='still':
        ts=[float(a) for a in ARG[1:]] or [.3]+[p[0]+(PL_[j+1][0] if j+1<len(PL_) else END)*0+max(.5,((PL_[j+1][0] if j+1<len(PL_) else END)-p[0])*.88) for j,p in enumerate(PL_)]+[END+1.5]
        print(NM,'dl',round(DUR,1),[round(p[0],1) for p in PL_]); print([ " ".join(x for x,_ in c[1]) for c in CAP])
        L=[cv2.resize(frame(int(a*FPS)),(360,640),interpolation=cv2.INTER_AREA) for a in ts]
        while len(L)%8: L.append(L[0]*0)
        cv2.imwrite(f'ark-{NM}.jpg',cv2.vconcat([cv2.hconcat(L[k:k+8]) for k in range(0,len(L),8)]))
    elif ARG[0]=='czesc': czesc(NM,frame,*map(int,ARG[1:4]))
    else:
        w=szum(.38,500,5000,.075); ef=[(c-.16,w) for c in CUTS+[END]]+[(x,pyk(.045,950)) for p in PL_ if p[1]!=F for x in p[2] if x<END]
        dzwiek(NM,DUR,ef); render(NM,frame,DUR)
