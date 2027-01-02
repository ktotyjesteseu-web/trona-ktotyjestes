"""Sceny i napisy 1920x1080 do odcinka benzo. Scena f(u,d,C): u czas sceny, d dlugosc, C lista czasow wejsc (sek. od startu sceny)."""
import sys,math,random,numpy as np,cv2,cairocffi as cairo
sys.path.insert(0,'/home/claude/rolka-przewodnik'); import rolka as R
W,H=1920,1080; R.W,R.H=W,H
from rolka import fig,sit,limb,font,text,tw,ss,eo,cl,lerp,GL,GOLD,TXT,MUT,AMB
sin,cos,pi=math.sin,math.cos,math.pi; RED=(1.0,.36,.28); FL=850
R.BASE=BASE=np.full((H,W,3),11,np.uint8)
WARM=R.radial(W/2,560,1150,(0.20,0.14,0.06)); COLD=R.radial(W/2,520,1100,(0.05,0.07,0.10)); REDB=R.radial(W/2,520,1100,(.30,.06,.03))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(np.clip(1-(((xx/W-.5)**2)*.8+((yy/H-.5)**2)*.8),.55,1)*255).astype(np.uint8)[...,None].repeat(3,2)
Fr=R.Fr
def tlo(k='w',pod=.55):
    f=Fr(cv2.add(BASE,{'w':WARM,'c':COLD,'r':REDB}[k]))
    if pod: f.add(lambda c:(c.rectangle(0,FL,W,3),c.set_source_rgba(*GOLD,pod),c.fill()),20,.6)
    return f
def fin(f): return cv2.multiply(f.im,VIG,scale=1/255)
def P(c,col=GL,a=1.,lw=6): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col,a); c.set_line_width(lw); c.new_path()
def rr(c,x,y,w,h,r=18): c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def tx(c,s,x,y,sz,col=GL,a=1.,al=0,mx=1700,fo="Anton",b=False,sp=1):
    if a<=0: return
    font(c,fo,sz,b); w=tw(c,s,sp)
    if w>mx: font(c,fo,sz*mx/w,b)
    c.set_source_rgba(*col,a); text(c,s,x,y,sp,al)
def wj(c,s,x,y,sz,col,p,al=0,**k): tx(c,s,x,y+(1-p)*24,sz,col,p,al,**k)
def g(C,i,d=99): return C[i] if i<len(C) and C[i] is not None else d
def idz(f,x,h=430,ph=0.,st=1.,col=GL,k=1.,hands=None):
    s=sin(ph)*14*st; y=FL-abs(cos(ph))*6*st; q=h/100
    f.people(lambda c: fig(c,x,y,h,hands=hands or ((-1,(x-13*q+s*2.2,y-46*q)),(1,(x+13*q-s*2.2,y-46*q))),lean=2*st,feet=(-4-s,4+s)),col,k)
# ---------------- sceny pelnoekranowe
def spacer(u,d,C):
    """pcha wozek; IDZ / ODDYCHAJ"""
    f=tlo('w'); x=lerp(560,900,u/d); ph=u*4.2; h=420; q=h/100
    def dz(c):
        for i in range(7):
            X=(i*330-u*70)%2310-200; c.set_source_rgba(*MUT,.30); c.set_line_width(5); c.move_to(X,FL); c.line_to(X,FL-170-40*(i%3)); c.stroke(); c.arc(X,FL-230-40*(i%3),74+12*(i%2),0,7); c.stroke()
        for i in range(24): X=(i*100-u*70)%2400-200; c.rectangle(X,FL-62,8,62); c.set_source_rgba(*MUT,.20); c.fill()
    f.add(dz,18,.3)
    wx=x+330; wy=FL-150
    def wo(c):
        P(c,GL,1,8); c.arc(wx,wy-40,112,0,pi); c.close_path(); c.set_source_rgba(.05,.05,.05,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke()
        c.move_to(wx+112,wy-40); c.arc_negative(wx,wy-40,112,0,-pi*.62); c.line_to(wx,wy-40); c.close_path(); c.set_source_rgba(.10,.08,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke()
        c.move_to(wx-112,wy-40); c.line_to(x+27*q,FL-62*q); c.stroke()
        for o in (-70,70):
            c.arc(wx+o,FL-36,36,0,7); c.stroke()
            for k in range(4): a=u*2.6+k*pi/2; c.move_to(wx+o,FL-36); c.line_to(wx+o+34*cos(a),FL-36+34*sin(a))
            c.set_line_width(4); c.stroke(); c.set_line_width(8); c.move_to(wx+o,FL-72); c.line_to(wx+o*.6,wy+62); c.stroke()
    f.add(wo,24,.45)
    idz(f,x,h,ph,hands=((-1,(x+22*q,FL-60*q)),(1,(x+27*q,FL-62*q))))
    def t(c):
        for i,(w,y) in enumerate((("IDŹ",180),("ODDYCHAJ",330))):
            a=g(C,i); p=eo(u,a,a+.25)
            if p>0: b=1+.05*max(0,sin((u-a)*pi*1.25+i*pi)); wj(c,w,W/2,y,140*b,(TXT,GL)[i],p)
    f.add(t,26,.45); return fin(f)
def tygodnie(u,d,C):
    """2-4 tygodnie kontra lata"""
    f=tlo('w',0); a,b=g(C,0),g(C,1)
    def t(c):
        p=eo(u,0,.3); wj(c,"ZALECENIE",240,250,54,MUT,p,-1)
        for i in range(4):
            q=eo(u,a+i*.16,a+.3+i*.16); rr(c,240+i*66,300,54,130,10); c.set_source_rgba(*GL,.12+.88*q); c.fill()
        wj(c,"2–4 TYGODNIE",560,410,120,GL,eo(u,a,a+.3),-1)
        z=ss(u,b,b+1.6)
        if u>b:
            wj(c,"A TY?",240,590,54,MUT,eo(u,b,b+.3),-1); n=int(208*z)
            for i in range(n): rr(c,240+(i%52)*24.6,630+(i//52)*62,18,50,5); c.set_source_rgba(*(GL if i<4 else RED),.95); c.fill()
            l=max(1,math.ceil(n/52)) if n else 1; tx(c,f"{l} {'ROK' if l==1 else 'LATA'}",1550,785,120,RED,min(1,z*3),-1,mx=290)
    f.add(t,26,.4); return fin(f)
def swiatlo(u,d,C):
    """ciemny pokoj, otwieraja sie drzwi"""
    p=ss(u,g(C,0),g(C,0)+1.2); f=tlo('c'); ww=300*p; x=1180
    def s(c):
        if p>0:
            gr=cairo.LinearGradient(x,0,x-900,0); gr.add_color_stop_rgba(0,1,.86,.5,.55*p); gr.add_color_stop_rgba(1,1,.8,.4,0)
            c.move_to(x,FL); c.line_to(x+ww,FL); c.line_to(x+ww-500,H); c.line_to(x-1000,H); c.close_path(); c.set_source(gr); c.fill()
            c.rectangle(x,FL-560,ww,560); c.set_source_rgba(1,.90,.62,1); c.fill()
        P(c,GL,1,7); c.rectangle(x,FL-560,300,560); c.stroke()
        if p<1: c.rectangle(x+ww,FL-560,300-ww,560); c.set_source_rgba(.06,.05,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,.9); c.set_line_width(5); c.stroke()
    f.add(s,70,.8*p+.2)
    h=430;q=h/100; e=ss(u,g(C,0)+.5,g(C,0)+1.0); r=1-ss(u,d-1.4,d-.4); X=700; k=e*max(r,.0)
    f.people(lambda c: fig(c,X,FL,h,hands=((-1,None),(1,(X+lerp(13,9,k)*q,FL-lerp(46,95,k)*q))),lean=-2*k),GL,1)
    f.add(lambda c:(wj(c,"SŁOŃCE SIĘ NIE ZEPSUŁO",W/2,150,76,TXT,eo(u,g(C,1),g(C,1)+.3)),wj(c,"OCZY MUSZĄ SIĘ PRZYZWYCZAIĆ",W/2,250,76,GL,eo(u,g(C,2),g(C,2)+.3))),24,.4); return fin(f)
def glowa(c,cx,cy,s):
    c.save(); c.translate(cx,cy); c.scale(s,s); c.new_path()
    c.move_to(-60,230); c.curve_to(-70,150,-100,120,-150,60); c.curve_to(-220,-60,-170,-230,10,-240); c.curve_to(160,-245,215,-130,205,-40)
    c.line_to(240,40); c.curve_to(245,58,225,62,212,64); c.line_to(210,110); c.curve_to(205,150,170,150,120,146); c.line_to(120,230); c.restore()
def mozdzek(u,d,C):
    f=tlo('w',0); cx,cy,s=620,560,1.45; a=g(C,0); p=eo(u,a,a+.5)
    def h(c):
        glowa(c,cx,cy,s); P2=(c.set_source_rgba(.05,.05,.05,.8),c.fill_preserve(),c.set_source_rgba(*GL,1),c.set_line_width(7),c.stroke())
        c.save(); c.translate(cx,cy); c.scale(s,s); P(c,MUT,.9,4)
        c.move_to(-120,20); c.curve_to(-170,-40,-130,-190,10,-195); c.curve_to(130,-195,170,-110,150,-50); c.curve_to(140,0,60,20,10,15); c.curve_to(-30,30,-80,40,-120,20); c.stroke()
        for k in range(6): c.move_to(-105+k*42,-20-18*(k%2)); c.curve_to(-120+k*42,-70,-70+k*40,-90,-90+k*42,-150+8*k); c.stroke()
        c.restore()
    f.add(h,26,.35)
    def m(c):
        if p<=0: return
        c.save(); c.translate(cx-78*s,cy+52*s); pu=1+.05*sin(u*5); c.scale(s*pu,s*pu*.72); c.arc(0,0,50,0,7); c.set_source_rgba(*GL,.9*p); c.fill_preserve(); c.clip(); P(c,(.2,.13,0),p,4)
        for k in range(-3,4): c.arc(0,-60,60+k*13+20,.75,2.4); c.stroke()
        c.restore(); P(c,GL,p,5); X=cx-20*s; c.move_to(X,cy+52*s); c.line_to(lerp(X,1060,p),cy+52*s); c.stroke()
    f.add(m,50,.8)
    f.add(lambda c:(wj(c,"MÓŻDŻEK",1090,560,150,GL,p,-1),wj(c,"RÓWNOWAGA I RUCH",1094,650,64,TXT,eo(u,g(C,1),g(C,1)+.3),-1),wj(c,"tu te leki działają bardzo mocno",1096,725,46,MUT,eo(u,g(C,2),g(C,2)+.3),-1,fo="Source Sans 3",b=True,sp=0)),26,.4); return fin(f)
def zegarek(u,d,C):
    """poziom leku i dziury miedzy tabletkami"""
    f=tlo('w',0); x0,x1,y0,y1=200,1720,330,820; T=ss(u,.2,g(C,0)+1.2)
    def lv(z): k=(z*4)%1; m=math.exp(-.89*2.6); lo=m if z>=.25 else 0; return lo+(1-lo)*k*9 if k<1/9 else math.exp(-(k-1/9)*2.6)
    def t(c):
        P(c,MUT,.7,4); c.move_to(x0,y0-40); c.line_to(x0,y1); c.line_to(x1,y1); c.stroke()
        yp=lerp(y1,y0,.34); c.set_dash([16,14]); c.move_to(x0,yp); c.line_to(x1,yp); c.set_source_rgba(*MUT,.6); c.stroke(); c.set_dash([])
        N=600; n=int(N*T)
        dz=eo(u,g(C,0),g(C,0)+.5)
        if dz>0:
            for i in range(0,n):
                z=i/N; v=lv(z)
                if v<.34 and (z*4)%1>.2: X=lerp(x0,x1,z); c.rectangle(X,yp,(x1-x0)/N+1,y1-yp); c.set_source_rgba(*RED,.42*dz); c.fill()
        P(c,GL,1,9)
        for i in range(n+1): z=min(i/N,.9999); X=lerp(x0,x1,z); Y=lerp(y1,y0,lv(z)*.95); (c.line_to if i else c.move_to)(X,Y)
        c.stroke()
        for k in range(4):
            z=k/4
            if T>=z: X=lerp(x0,x1,z)+8; rr(c,X-4,y1+34,76,34,17); c.set_source_rgba(*TXT,.95); c.fill(); c.set_source_rgba(.05,.05,.05,1); c.rectangle(X+33,y1+34,3,34); c.fill()
        wj(c,"PRZED KOLEJNĄ TABLETKĄ",W/2,150,86,TXT,eo(u,.1,.4)); wj(c,"MAŁE ODSTAWIENIE",W/2,262,86,RED,dz)
    f.add(t,24,.4); return fin(f)
def morze(c,u,amp,a=1.,y=700,x0=0,x1=W,fl=False):
    P(c,GL,a,8); X=x0; c.move_to(X,y+amp(X)*sin(X/120-u*2.2))
    while X<x1: X+=10; c.line_to(X,y+amp(X)*(sin(X/120-u*2.2)+.25*sin(X/47-u*3.1)))
    if fl: c.stroke_preserve(); c.line_to(x1,H); c.line_to(x0,H); c.close_path(); gr=cairo.LinearGradient(0,y-150,0,H); gr.add_color_stop_rgba(0,.95,.66,.12,.30*a); gr.add_color_stop_rgba(1,.3,.16,0,.05); c.set_source(gr); c.fill()
    else: c.stroke()
def schody(u,d,C):
    """schody zamieniaja sie w morze"""
    f=tlo('w',0); a=g(C,1); z=ss(u,a,a+.9)
    if z<1:
        def s(c):
            P(c,GL,1-z,8); n=9; c.move_to(330,870)
            for i in range(n):
                x=330+i*140; y=870-i*70; q=eo(u,i*.12,.2+i*.12)
                if q>0: c.line_to(x,y-70*q); c.line_to(x+140*q,y-70*q)
            c.stroke(); tx(c,"SCHODY",W/2-330,330,130,TXT,(1-z)*eo(u,g(C,0),g(C,0)+.3)); r=eo(u,a-.6,a-.3)*(1-z)
            if r>0: P(c,RED,r,16); c.move_to(320,285); c.line_to(860,285); c.stroke()
        f.add(s,26,.45)
    if z>0:
        f.add(lambda c:(morze(c,u,lambda X:95*z,z,740,fl=True),wj(c,"MORZE",W/2,360,190,GL,z)),40,.45)
    return fin(f)
def okna(u,d,C):
    """fale slabna, okna sie wydluzaja"""
    f=tlo('w',0); T=ss(u,0,d*.72); WN=[(560,90),(900,170),(1330,330)]
    def amp(X):
        a=lerp(150,34,X/W)
        for x,w in WN:
            if x<X<x+w: m=min(X-x,x+w-X); a*=1-min(1,m/28)*.96
        return a
    def t(c):
        c.save(); c.rectangle(0,0,W*T,H); c.clip()
        for i,(x,w) in enumerate(WN): rr(c,x,470,w,470,14); c.set_source_rgba(1,.88,.55,.16); c.fill_preserve(); c.set_source_rgba(*GL,.8); c.set_line_width(5); c.stroke()
        morze(c,u*.6,amp,1,710); c.restore()
        for i,(x,w) in enumerate(WN): q=ss(T*W,x+w*.6,x+w+60); tx(c,("GODZINA","PÓŁ DNIA","KILKA DNI")[i],x+w/2,430,44,GL,q)
        wj(c,"FALE SŁABNĄ",420,250,110,TXT,eo(u,g(C,0),g(C,0)+.3)); wj(c,"OKNA SĄ CORAZ DŁUŻSZE",1270,250,110,GL,eo(u,g(C,1),g(C,1)+.3),mx=1000)
    f.add(t,28,.4); return fin(f)
def szyba(u,d,C):
    """rodzina i tata za szyba, szyba peka"""
    f=tlo('c'); a=g(C,1); p=ss(u,a,a+.5); X=620
    f.people(lambda c: fig(c,X,FL,470),GL,.55+.45*p)
    f.people(lambda c:(fig(c,1230,FL,430,hands=((-1,(1165,FL-170)),(1,None))),fig(c,1120,FL,250)),GL,1.)
    f.people(lambda c: fig(c,1370,FL,290),GL,1.)
    def s(c):
        c.rectangle(0,300,W,H); c.clip(); c.move_to(860,300); c.line_to(940,330); c.line_to(940,FL+60); c.line_to(860,FL+20); c.close_path(); c.set_source_rgba(.75,.85,1,.20*(1-.6*p)); c.fill_preserve(); P0=(c.set_source_rgba(.85,.92,1,.9),c.set_line_width(5),c.stroke())
        if p>0:
            rnd=random.Random(5); P(c,TXT,.95,4)
            for k in range(11):
                an=k*2*pi/11+rnd.random()*.3; x,y=900,560; c.move_to(x,y)
                for j in range(4): L=70*p*rnd.uniform(.6,1.3); x+=cos(an)*L*.5; y+=sin(an)*L*1.4; x=cl(x,862,938); an+=rnd.uniform(-.4,.4); c.line_to(x,y)
                c.stroke()
    f.add(s,40,.4)
    f.add(lambda c:(wj(c,"NIE JEST ZŁY. NIE JEST ZŁA.",W/2,130,84,TXT,eo(u,g(C,2),g(C,2)+.3)) if u<a else wj(c,"ZNOWU CZUJESZ",W/2,130,100,GL,p),wj(c,"JEST ZA SZYBĄ",W/2,235,84,GL,eo(u,g(C,0),g(C,0)+.3)) if u<a else None),24,.4); return fin(f)
def oddech(u,d,C):
    """kolo oddechowe: wdech 3 s, wydech 5 s"""
    f=tlo('w',0); a=[x for x in C if x is not None]; k=1.; w=""
    for i,x in enumerate(a):
        if u>=x:
            e=u-x; n=a[i+1] if i+1<len(a) else d+2
            if i%2==0: w="WDECH"; k=1+.55*ss(e,0,min(3,n-x))
            else: w="DŁUGI WYDECH"; k=1.55-.55*ss(e,0,min(5,n-x))
    def t(c):
        for r,al in ((260,.10),(215,.16),(170,.95)):
            c.arc(W/2,560,r*k,0,7); c.set_source_rgba(*GL,al)
            if al<.5: c.fill()
            else: c.set_line_width(9); c.stroke()
        tx(c,"OPUŚĆ RAMIONA" if not w else w,W/2,590,84 if w=="WDECH" else 60,TXT,1,mx=330*k)
    f.add(t,60,.5); return fin(f)
def badanie(u,d,C):
    """2 x 100 osob: 5 i 27"""
    f=tlo('w',0); A,B=g(C,0),g(C,1)
    def t(c):
        for s,(x0,n,ti,w,col) in enumerate(((190,5,A,"BEZ BROSZURY",MUT),(1060,27,B,"Z BROSZURĄ",TXT))):
            tx(c,w,x0+335,190,72,col,eo(u,.1+s*.2,.4+s*.2))
            for i in range(100):
                X=x0+34+(i%20)*33.4; Y=270+(i//20)*88; on=i<n; q=eo(u,ti+i*.03,ti+.25+i*.03) if on else 0
                c.set_source_rgba(*(GL if q>0 else MUT),max(.30*eo(u,.1,.5),q)); s_=1+.35*sin(min(1,q)*pi); c.new_path(); c.arc(X,Y,9*s_,0,7); c.fill(); rr(c,X-11*s_,Y+13,22*s_,36,9); c.fill()
            m=ss(u,ti,ti+.03*n+.2); 
            if u>ti: tx(c,f"{round(n*m)} NA 100",x0+335,880,150 if s else 110,GL if s else TXT,1)
        tx(c,"tyle osób przestało brać w ciągu pół roku",W/2,985,46,MUT,eo(u,.3,.7),fo="Source Sans 3",b=True,sp=0)
    f.add(t,24,.4); return fin(f)
def most(u,d,C):
    f=tlo('w',0); x=lerp(250,1650,u/d); yb=lambda X:700-150*(1-((X-W/2)/(W/2))**2)
    def m(c):
        P(c,GL,1,9); c.move_to(0,yb(0)); [c.line_to(X,yb(X)) for X in range(0,W+20,20)]; c.stroke(); c.set_line_width(5)
        for X in range(60,W,120): c.move_to(X,yb(X)); c.line_to(X,H if X in(420,1500) else 760+90*(((X-W/2)/(W/2))**2)); c.stroke()
        c.move_to(0,850); [c.line_to(X,760+90*(((X-W/2)/(W/2))**2)) for X in range(0,W+20,20)]; c.stroke(); morze(c,u,lambda X:12,.5,960)
    f.add(m,26,.45)
    global FL; o=FL; FL=yb(x); idz(f,x,270,u*4.6); FL=o
    f.add(lambda c:(wj(c,"MOST,",W/2-20,190,150,GL,eo(u,g(C,0),g(C,0)+.3),1),wj(c,"A NIE DOM",W/2+20,190,150,TXT,eo(u,g(C,1),g(C,1)+.3),-1)),26,.45); return fin(f)
# ---------------- panel obok Marka
_m=np.clip(1-(np.arange(W)-560)/560,0,1)**1.1; MSK=(255*(1-_m*.985)).astype(np.uint8)
def panel(im,u,d,L,dx=0,kol=GL):
    """L: [(czas,tekst,rozmiar,kolor,odstep,krotka kreska?)] ; Marek odsuwa sie w prawo"""
    p=ss(u,0,.45)*(1-ss(u,d-.45,d))
    m=cv2.convertScaleAbs(MSK,alpha=p,beta=255*(1-p)); m=cv2.merge([np.repeat(m.reshape(1,-1),H,0)]*3); im=cv2.multiply(im,m,scale=1/255)
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(q); AD=[]
    for p1,p2 in zip(L,L[1:]):
        m1,m2=p1[1][0]=="~",p2[1][0]=="~"; AD.append(p2[2]*(.86 if not m2 else .80)+(30 if not m1 and not m2 else 26 if m1 and m2 else 44))
    AD.append(0); top=L[0][2]*.86; hh=top+sum(AD); y=H/2-hh/2+top
    k=eo(u,.15,.6)*(1-ss(u,d-.45,d)); c.rectangle(110,H/2-hh/2-26,9,(hh+62)*k); c.set_source_rgba(*kol,k); c.fill()
    for (a,s,sz,col,_),od in zip(L,AD):
        e=eo(u,a,a+.3)*(1-ss(u,d-.4,d-.05)); S=s.startswith("~"); tx(c,s.lstrip("~"),160-(1-e)*40,y,sz,col,e,-1,mx=730,fo="Source Sans 3" if S else "Anton",b=S,sp=0 if S else 1); y+=od
    b=R.buf(q); return cv2.add(cv2.multiply(im,255-cv2.merge([b[:,:,3]]*3),scale=1/255),b[:,:,:3].copy())
def pasek(im,u,d,a,b,ik=None):
    """belka u dolu po lewej"""
    p=eo(u,0,.4)*(1-ss(u,d-.35,d)); q=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(q); font(c,"Anton",64); w1=tw(c,a,1); font(c,"Source Sans 3",38,True); w=max(w1,tw(c,b))+90
    c.rectangle(90,810,w*p,170); c.clip_preserve(); c.set_source_rgba(.043,.043,.043,.90); c.fill(); c.rectangle(90,810,10,170); c.set_source_rgba(*GL,1); c.fill()
    tx(c,a,135,892,64,GL,1,-1); tx(c,b,136,950,38,TXT,1,-1,fo="Source Sans 3",b=True,sp=0)
    m=R.buf(q); return cv2.add(cv2.multiply(im,255-cv2.merge([m[:,:,3]]*3),scale=1/255),m[:,:,:3].copy())
def klik(im,u,d):
    """subskrypcja + lapka"""
    p=eo(u,0,.4)*(1-ss(u,d-.35,d)); on=u>d*.45; q=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(q); y=1080-250*p; e=1-.08*max(0,1-abs(u-d*.45)*8)
    c.translate(400,y+60); c.scale(e,e); rr(c,-290,-60,430,120,60); c.set_source_rgba(*(( .20,.20,.20) if on else (.90,.12,.10)),.97); c.fill(); tx(c,"SUBSKRYBUJESZ" if on else "SUBSKRYBUJ",-75,24,60,TXT,1,mx=370)
    c.new_path(); c.arc(230,0,60,0,7); c.set_source_rgba(.08,.08,.08,.95); c.fill(); L=u>d*.7; P(c,GL if L else TXT,1,6)
    c.move_to(206,26); c.line_to(206,-6); c.line_to(222,-32); c.curve_to(236,-34,236,-20,230,-8); c.line_to(256,-8); c.curve_to(262,4,258,24,250,26); c.close_path(); (c.fill_preserve() if L else None); c.stroke()
    m=R.buf(q); return cv2.add(cv2.multiply(im,255-cv2.merge([m[:,:,3]]*3),scale=1/255),m[:,:,:3].copy())
