"""python3 rolki.py NAZWA still|render – pionowe rolki z odcinka benzo"""
import sys,os,json; NM=sys.argv[1]; ARG=sys.argv[2:]; sys.argv=[sys.argv[0]]+ARG
sys.path.insert(0,'/home/claude/syn'); sys.path.insert(0,'/home/claude/tt/v2'); os.chdir('/home/claude/syn')
from silnik import *; import silnik, plansza as PL
PL.TYT['XA']="Dorosły syn pije i Cię nie szanuje?"
sin,cos,pi=math.sin,math.cos,math.pi
_sv=dict(vars(silnik.R))
import plan as PN, sc4 as S3; vars(silnik.R).update(_sv); WD=PN.WD; on=PN.on; INK=(.06,.05,.045)
POP={'nawódkę.':'na wódkę','siada':'siadacie','cię':'cię','tługów':'długów','niemowlenciu.':'niemowlęciu','lekcewasz':'lekceważ','płacz':'płać','Leczysz':'Leżysz'}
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
def dymek(c,x,y,w,h,col,a,lewo=True,p=1):
    rr(c,x,y,w,h,36); c.set_source_rgba(*col,a*p); c.fill(); c.new_path(); xx=x+70 if lewo else x+w-70; c.move_to(xx,y+h-2); c.line_to(xx+(-40 if lewo else 40),y+h+46); c.line_to(xx+(60 if lewo else -60),y+h-2); c.close_path(); c.fill()
GOSC=(.95,.55,.16)
def klucz2(u,d,C):
    f=tlo(WARM,0); X,Y=600,830
    def t(c):
        p=eo(u,0,.3); rr(c,X-170,Y-330,340,660,44); c.set_source_rgba(.075,.07,.065,p); c.fill_preserve(); c.set_source_rgba(*GL,.9*p); c.set_line_width(8); c.stroke()
        rr(c,X-55,Y-260,400,70,35); c.set_source_rgba(.12,.105,.08,p); c.fill_preserve(); c.set_source_rgba(*GL,.9*p); c.set_line_width(7); c.stroke()
        c.new_path(); c.arc(X,Y+70,78,0,7); c.set_source_rgba(.03,.03,.03,p); c.fill_preserve(); c.set_source_rgba(*GL,p); c.stroke(); c.new_path(); c.arc(X,Y+54,22,0,7); c.fill(); c.move_to(X-10,Y+58); c.line_to(X+10,Y+58); c.line_to(X+17,Y+114); c.line_to(X-17,Y+114); c.close_path(); c.set_source_rgba(*GL,.95*p); c.fill()
        S3.klucz(c,X-70+26*sin(u*5.2),Y+70+62*sin(u*3.1+.6)+20*sin(u*8.3),1.5,GL,eo(u,.05,.45))
        wj(c,"2:00 W NOCY",W/2,360,190,TXT,eo(u,0,.25)); wj(c,"JUŻ WIESZ, JAKI WRÓCIŁ",W/2,1295,104,GL,eo(u,C[0],C[0]+.3))
    f.add(t,28,.4); return f.im
def sen(u,d,C):
    f=tlo(WARM,0); Y=1180; k=.65+.35*sin(u*2.2)
    def s(c):
        gr=cairo.LinearGradient(0,Y-6,0,Y+260); gr.add_color_stop_rgba(0,1,.8,.35,.75*k); gr.add_color_stop_rgba(1,1,.7,.2,0); c.move_to(770,Y); c.line_to(1000,Y); c.line_to(1080,Y+260); c.line_to(560,Y+260); c.close_path(); c.set_source(gr); c.fill(); P(c,GL,.9,7); c.rectangle(770,Y-560,230,560); c.stroke(); c.rectangle(770,Y-10,230,10); c.set_source_rgba(1,.85,.45,1); c.fill()
        P(c,GL,.9,8); c.move_to(70,Y-240); c.line_to(70,Y); c.move_to(70,Y-90); c.line_to(700,Y-90); c.line_to(700,Y); c.stroke(); rr(c,88,Y-130,140,38,17); c.set_source_rgba(*MUT,.55); c.fill()
    f.add(s,34,.45); b=3*sin(u*1.6); f.people(lambda c:S3.lezy(c,165,Y-128,.98),GL,1)
    def o(c):
        c.move_to(250,Y-92); c.curve_to(265,Y-205-b,400,Y-215-b,540,Y-200); c.curve_to(620,Y-190,675,Y-150,680,Y-92); c.close_path(); c.set_source_rgba(.10,.11,.14,1); c.fill_preserve(); c.set_source_rgba(*GL,.9); c.set_line_width(6); c.stroke(); c.new_path(); c.arc(174,Y-164,8,0,7); c.set_source_rgba(*TXT,1); c.fill()
        wj(c,"UDAJESZ, ŻE ŚPISZ",W/2,350,150,TXT,eo(u,0,.25)); wj(c,"WE WŁASNYM DOMU",W/2,490,120,GL,eo(u,C[0],C[0]+.3))
    f.add(o,22,.35); return f.im
def dwie(u,d,C):
    f=tlo(WARM,0); a,b=C
    def t(c):
        for i,(x,l1,l2,col,ti) in enumerate(((0,"WIE,","KTO GO KOCHA",GL,a),(0,"I WIE,","KOGO MOŻE OSZUKAĆ",RED,b))):
            p=eo(u,ti-.05,ti+.3); y=320+i*480
            if p<=0: continue
            rr(c,80,y,920,430,32); c.set_source_rgba(*col,.13*p); c.fill_preserve(); c.set_source_rgba(*col,.9*p); c.set_line_width(7); c.stroke()
            if i==0: S3.serce_(c,W/2,y+150,(1.7+.12*max(0,sin(u*6))),(1,.45,.30),p)
            else: S3.butelka(c,W/2,y+235,200,RED,p,.7)
            tx(c,l2,W/2,y+375,130,TXT if i==0 else RED,p,mx=840)
    f.add(t,26,.35); return f.im
def skutek(u,d,C):
    f=tlo(WARM,0); a,b,e,g_=C
    def t(c):
        tx(c,"KTO RANO CZUJE SKUTKI?",W/2,360,120,TXT,eo(u,0,.3),mx=940)
        for i,(s_,on_,x1,x2) in enumerate((("DZWONISZ: „MA GRYPĘ”","ON ŚPI",a,b),("SPŁACASZ POŻYCZKĘ","ON MA CZYSTE KONTO",e,g_))):
            p=eo(u,x1-.1,x1+.25); q=eo(u,x2-.1,x2+.2); y=430+i*430
            if p<=0: continue
            rr(c,70,y,940,390,28); c.set_source_rgba(*MUT,.10*p); c.fill_preserve(); c.set_source_rgba(*MUT,.35*p); c.set_line_width(5); c.stroke(); tx(c,s_,W/2,y+120,100,TXT,p,mx=860)
            if q>0: rr(c,110,y+170,340,180,20); c.set_source_rgba(*RED,.9*q); c.fill(); tx(c,"TY",280,y+312,150,INK,q); tx(c,on_,730,y+290,84,GL,eo(u,x2+.5,x2+.8),mx=460)
    f.add(t,26,.35); return f.im
def milosc(u,d,C):
    f=tlo(WARM,0); a,b=C
    def t(c):
        tx(c,"MIŁOŚĆ JEST W OBU",W/2,360,140,TXT,eo(u,0,.3),mx=940)
        for i,(l,col,ti) in enumerate((("KARMI SYNA",GL,a),("KARMI PICIE",RED,b))):
            p=eo(u,ti-.1,ti+.25); y=430+i*430
            if p<=0: continue
            rr(c,70,y,940,390,28); c.set_source_rgba(*col,.14*p); c.fill_preserve(); c.set_source_rgba(*col,.9*p); c.set_line_width(7); c.stroke()
            if i==0: P(c,GL,p,10); c.arc(250,y+215,95,0,pi); c.close_path(); c.stroke(); c.move_to(185,y+318); c.line_to(315,y+318); c.stroke(); [(c.move_to(205+k_*45,y+180),c.curve_to(185+k_*45,y+150,230+k_*45,y+135,205+k_*45,y+95+5*sin(u*4+k_)),c.stroke()) for k_ in range(3)]
            else: S3.butelka(c,250,y+350,300,RED,p,.8)
            tx(c,l,670,y+250,140,col,p,mx=560)
    f.add(t,26,.35); return f.im
def licz(u,d,C):
    f=tlo(WARM,0); a,b,e,g_=C; z=ss(u,a,b+.5); k=1-ss(u,e-.2,e+.1)
    def t(c):
        tx(c,"25 ZŁ DZIENNIE",W/2,360,170,TXT,eo(u,0,.25),mx=940); n=int(365*z)
        for i in range(365): x=92+(i%28)*32.2; y=425+(i//28)*33; c.rectangle(x,y,24,25); c.set_source_rgba(*(GL if i<n else MUT),.95 if i<n else .16); c.fill()
        v=int(9125*z); tx(c,f"{v//1000} {v%1000:03d} ZŁ" if v>=1000 else f"{v} ZŁ",W/2,1180,270,GL,eo(u,a,a+.3)*k,mx=900); sm(c,"w rok, na alkohol",W/2,1265,62,MUT,eo(u,a,a+.3)*k)
        r=eo(u,e,e+.35); tx(c,"TO URLOP.",W/2,1140,220,GL,r,mx=900); tx(c,"TWÓJ.",W/2,1310,170,TXT,eo(u,g_-.05,g_+.25))
    f.add(t,24,.35); return f.im
def zdanie(u,d,C):
    f=tlo(WARM,0); a,b,e=C
    def t(c):
        tx(c,"POWIEDZ TO TAK:",W/2,340,120,TXT,eo(u,0,.25))
        p=eo(u,a-.1,a+.2); dymek(c,80,410,900,200,GL,1,True,p); tx(c,"„KOCHAM CIĘ",530,555,130,INK,p,mx=800)
        q=eo(u,b-.1,b+.2); dymek(c,80,690,900,300,GL,1,True,q); tx(c,"I DLATEGO NIE DAM CI",530,815,100,INK,q,mx=800); tx(c,"PIENIĘDZY.",530,945,120,INK,q,mx=800)
        g=eo(u,e-.1,e+.2); dymek(c,80,1070,900,200,GL,1,True,g); tx(c,"MOGĘ ZROBIĆ CI OBIAD”",530,1205,100,INK,g,mx=800)
    f.add(t,24,.3); return f.im
def kapcie(u,d,C):
    f=tlo(WARM,0); a,b=C; Y=1190
    f.add(lambda c:(S3.dom(c,290,Y,440,560,GL,.85,7),S3.dom(c,790,Y,440,560,MUT,.6,7),P(c,GL,.9,8),c.move_to(200,Y-106),c.line_to(330,Y-106),c.move_to(208,Y-104),c.line_to(208,Y),c.move_to(322,Y-104),c.line_to(322,Y),c.move_to(206,Y-106),c.line_to(196,Y-250),c.stroke()),22,.35)
    f.people(lambda c:R.sit(c,262,Y,380,1,None,.5),GL,1); f.people(lambda c:S3.fig(c,820,Y,390,hands=((-1,(738,Y-222)),(1,None))),GOSC,1); k=eo(u,a-.1,a+.2)
    def t(c):
        for i in range(2): rr(c,330+i*38,Y-22,58,22,10); c.set_source_rgba(1,.45,.35,k); c.fill()
        S3.butelka(c,736,Y-208,105,GOSC,1,.5); tx(c,"TY, U SĄSIADKI",290,Y+95,72,GL,k,mx=440); tx(c,"ON, U CIEBIE",790,Y+95,72,GOSC,eo(u,b-.1,b+.2),mx=440); tx(c,"KTO MA WYJŚĆ?",W/2,390,180,TXT,eo(u,0,.25),mx=940)
    f.add(t,22,.35); return f.im
def nakaz(u,d,C):
    f=tlo(WARM,0); a=C[0]; Y=1150; q=ss(u,a,a+1.6); x=lerp(440,980,q); bl=.5+.5*sin(u*8)
    f.add(lambda c:(c.rectangle(0,0,W,H),c.set_source_rgba(.15,.3,1,.05*bl),c.fill(),S3.dom(c,350,Y,560,560,GL,1,8)),0)
    f.people(lambda c:S3.fig(c,220,Y,340),GL,1); f.people(lambda c:S3.fig(c,x,Y,410,lean=3*(0<q<1),feet=(-5-9*sin(u*7),5+9*sin(u*7)) if 0<q<1 else (-5,5)),GOSC,1); f.people(lambda c:S3.fig(c,725,Y,395,hands=((-1,None),(1,(830,Y-290)))),(.45,.65,1.),1)
    def t(c):
        rr(c,690,Y-418,70,20,8); c.set_source_rgba(.45,.65,1.,1); c.fill(); tx(c,"POLICJA MOŻE KAZAĆ",W/2,325,125,TXT,eo(u,0,.25),mx=940); tx(c,"WYJŚĆ JEMU",W/2,520,145,GL,eo(u,a-.1,a+.25)); sm(c,"gdy przemoc zagraża życiu albo zdrowiu",W/2,1270,48,MUT,eo(u,.1,.4))
    f.add(t,24,.35); return f.im
def dni14(u,d,C):
    f=tlo(WARM,0)
    def t(c):
        tx(c,"OD RAZU, NA 14 DNI",W/2,390,170,GL,eo(u,0,.25),mx=940)
        for i in range(14):
            p=eo(u,.1+i*.05,.35+i*.05); x=86+(i%4)*232+(116*2 if i>=12 else 0); y=440+(i//4)*168; rr(c,x,y,212,150,18); c.set_source_rgba(*GL,.88*p); c.fill(); tx(c,str(i+1),x+106,y+116,106,INK,p)
        wj(c,"SĄD MOŻE PRZEDŁUŻYĆ",W/2,1240,110,TXT,eo(u,C[0]-.1,C[0]+.2)); sm(c,"źródło: gov.pl, Ministerstwo Sprawiedliwości",W/2,1305,38,MUT,eo(u,.2,.5))
    f.add(t,24,.3); return f.im
def telefon(u,d,C):
    f=tlo(WARM,0)
    def t(c):
        p=eo(u,0,.25); tx(c,"NIEBIESKA LINIA",W/2,480,170,TXT,p,mx=940); q=eo(u,C[0]-.1,C[0]+.3); rr(c,70,580,940,330,36); c.set_source_rgba(*GL,.95*q); c.fill(); tx(c,"800 120 002",W/2,815,210,INK,q,mx=860)
        wj(c,"BEZPŁATNA",W/2,1080,150,GL,eo(u,C[1]-.1,C[1]+.2)); wj(c,"MOŻESZ TYLKO ZAPYTAĆ",W/2,1230,110,TXT,eo(u,C[2]-.1,C[2]+.2))
    f.add(t,26,.35); return f.im
F='F'
R_={
's1':([(184.85,194.75),(195.15,201.55),(940.2,951.75),(952.55,960.95)],["DRUGA W NOCY.","KLUCZ W ZAMKU"],[(0,F),(187.6,klucz2,192.0),(195.2,sen,197.6),(199.6,F),(950.4,dwie,950.6,953.2),(955.95,F)]),
's2':([(424.7,427.95),(429.15,436.5),(437.2,441.4),(442.1,448.7),(456.1,463.1),(463.8,468.6),(468.9,476.9)],["POMAGASZ SYNOWI,","CZY JEGO PICIU?"],[(0,F),(437.25,skutek,437.4,439.3,442.3,444.2),(456.15,F),(468.95,milosc,472.0,474.4)]),
's3':([(591.55,602.05),(602.25,611.05),(611.1,617.85)],["SYN PROSI O PIENIĄDZE?","POWIEDZ MU TO"],[(0,F),(594.2,licz,595.0,597.5,599.3,601.4),(602.3,F),(604.35,zdanie,604.5,605.3,607.3),(609.15,F)]),
's4':([(771.4,779.65),(780.6,802.2),(802.65,816.65)],["BOISZ SIĘ WŁASNEGO","SYNA?"],[(0,F),(774.4,kapcie,776.9,778.4),(780.65,F),(790.85,nakaz,792.6),(795.05,dni14,799.5),(802.65,telefon,805.1,808.7,809.6),(811.55,F)]),
}
DEP={'s1':[(941.0,942.15,"KIEDYŚ|SAM PIŁEM",GL),(944.5,946.5,"MOŻE|NIGDY",TXT),(956.2,958.2,"KOCHAJ|DALEJ",GL),(958.9,960.95,"STOP|OSZUKIWANIU",RED)],
's2':[(433.0,434.6,"KTO POCZUJE|SKUTKI?",GL),(435.3,436.5,"ON CZY|TY?",RED),(456.2,457.4,"A TERAZ|ODWROTNIE",TXT),(458.0,459.8,"WIEZIESZ|DO PORADNI",GL),(460.0,463.1,"OBIAD, GDY|TRZEŹWY",GL),(467.0,468.6,"TO JEST|POMOC",GL)],
's3':[(609.2,610.9,"BEZ|WYKŁADU",GL),(612.6,614.6,"TO JUŻ|NEGOCJACJE",RED),(615.2,617.85,"ON MA|WPRAWĘ",RED)],
's4':[(780.7,783.0,"PRAWO JEST|PO TWOJEJ STRONIE",GL),(783.9,787.3,"PRZEMOC?",RED),(811.6,813.9,"TO NIE|DONOS",TXT),(814.6,816.65,"DALEJ|NIE",GL)]}
PAS={'s1':"W kryzysie: 112 · telefon zaufania 116 123",'s2':"Pije codziennie? Nie zmuszaj z dnia na dzień.",'s3':"Poradnia uzależnień: bezpłatna, bez skierowania",'s4':"Bije albo grozi? Dzwoń 112"}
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
    return END+50 if t>990 else END
PL_=[(m(p[0]),p[1],[m(x) for x in p[2:]]) for p in PLAN]; CUTS=[p[0] for p in PL_][1:]
if not os.path.exists(f'{NM}-czysty.mov'):
    fc="".join(f"[{2*i}:v]fps=30,crop=2880:1620:138:165,setsar=1[v{i}];[{2*i+1}:a]highpass=f=60,equalizer=f=130:t=q:w=.9:g=4.5,equalizer=f=430:t=q:w=1:g=-3,equalizer=f=3000:t=q:w=.9:g=1.5,afade=t=in:d=0.008,afade=t=out:st={b-a-.008:.3f}:d=0.008[a{i}];" for i,(a,b) in enumerate(SG))
    fc+="".join(f"[v{i}][a{i}]" for i in range(len(SG)))+f"concat=n={len(SG)}:v=1:a=1[v][a];[a]acompressor=threshold=-24dB:ratio=2:attack=15:release=200:makeup=1,deesser=i=0.25,loudnorm=I=-14:TP=-1.5:LRA=9[al];[v]hqdn3d=1.2:1:3:3[vv]"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*sum([["-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i","film.mov","-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i","gate.wav"] for a,b in SG],[]),"-filter_complex",fc,"-map","[vv]","-map","[al]","-c:v","libx264","-preset","veryfast","-crf","15","-g","15","-c:a","pcm_s16le","-ar","48000",f"{NM}-czysty.mov"],check=True)
T=Twarz(NM)
_k=open('kam.py').read().replace("W,H=1920,1080","W,H=1080,1920").replace("(('C',960),('R',1370),('L',560))","(('C',540),)").replace("H-H*s","H-1080*s").replace("M=np.float32([[s,0,ox],[0,s,oy]]); im=","M=np.float32([[s/1.5,0,ox],[0,s/1.5,oy]]); im=").replace("_bg(1380)","_bg(540)").replace("(Y-360)/540","(Y-760)/720").replace("np.arange(H)-820","np.arange(H)-1330"); KV={}; exec(_k,KV)
from czysc import czysc; import importlib
_wl=np.load('wall.npy'); _wr=np.array([160.,174.,193.])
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
        if NM=='s2': w={'jako':'jak','drużnić,':'odróżnić,'}.get(w,w)
        if (NM=='s3' and a<591.55) or w in '–-' or (NM=='s2' and w=='cię'): continue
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
            for j_,l in enumerate(HOOK): wj(c,l,W/2,325+j_*168,140,TXT if j_==0 else (GL),1 if t0==0 else 0,mx=990)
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
        rr(c,W/2-450,1560,900,64,14); c.set_source_rgba(.03,.03,.03,.72); c.fill(); tx(c,PAS[NM],W/2,1604,38,TXT,.95,mx=850,fo="Source Sans 3",b=True)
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
