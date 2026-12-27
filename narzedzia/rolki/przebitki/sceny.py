"""Biblioteka scen: kazda f(t,u,d) – t czas filmu, u czas sceny, d dlugosc sceny."""
from silnik import *
from halt import ik
sin,cos,pi=math.sin,math.cos,math.pi
def ram(c,col=GL,a=1.,lw=6): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col,a); c.set_line_width(lw); c.new_path()
def tlo(k='w',pod=.55):
    f=Fr(cv2.add(BASE,{'w':WARM,'c':COLD,'r':R.radial(W/2,820,900,(.42,.08,.04))}[k]))
    if pod: f.add(lambda c:(c.rectangle(0,FL,W,3),c.set_source_rgba(*GOLD,pod),c.fill()),20,.6)
    return f
def rr(c,x,y,w,h,r=18): c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def tx(c,s,x,y,sz,col=GL,a=1.,al=0,mx=900):
    font(c,"Anton",sz); w=tw(c,s,1)
    if w>mx: font(c,"Anton",sz*mx/w)
    c.set_source_rgba(*col,a); text(c,s,x,y,1,al)
def idz(f,x,h=520,ph=0.,st=1.,col=GL,k=1.,lean=2.,dl=None):
    s=sin(ph)*14*st; y=FL-abs(cos(ph))*7*st; q=h/100
    f.people(lambda c: fig(c,x,y,h,hands=((-1,(x-13*q+s*2.5,y-46*q)),(1,dl or (x+13*q-s*2.5,y-46*q))),lean=lean*st,feet=(-4-s,4+s)),col,k)
def stoj(f,x,h=520,col=GL,k=1.,y=None,**a): f.people(lambda c: fig(c,x,y or FL,h,**a),col,k)
def but(f,cx,top,bw,nw,lv,t,a=1.,bot=None):
    bot=bot or FL; f.add(lambda c: liquid(c,cx,top,bot,bw,nw,lv,t,a),50,.5); f.add(lambda c: glass(c,cx,top,bot,bw,nw,a),36,.6)
def stol(f,x,w,y=1000):
    def d(c): c.set_source_rgb(.03,.03,.03); c.rectangle(x,y,w,18); c.fill_preserve(); c.set_source_rgba(*GOLD,.95); c.set_line_width(4); c.stroke(); [(c.move_to(X,y+20),c.line_to(X,FL),c.stroke()) for X in (x+28,x+w-28)]
    f.over(d)
def chmura(c,x,y,rx,ry,sx,sy,col=MUT):
    c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.05,.05,.05,.9); c.fill_preserve(); c.set_source_rgba(*col,.95); c.set_line_width(5); c.set_dash([16,14]); c.stroke(); c.set_dash([])
    for k,r in ((.35,20),(.72,12)): c.new_path(); c.arc(lerp(x+(sx-x)*.45,sx,k),lerp(y+ry,sy,k),r,0,7); c.stroke()

def kalendarz(n=15,zle=(9,),rows=3):
    def s(t,u,d):
        f=tlo('w',0)
        def g(c):
            rr(c,150,330,780,rows*230+150,26); c.set_source_rgba(.05,.05,.05,.9); c.fill_preserve(); ram(c,GL,1,6); rr(c,150,330,780,rows*230+150,26); c.stroke(); c.move_to(150,440); c.line_to(930,440); c.stroke()
            for x in (330,750): c.move_to(x,290); c.line_to(x,370); c.stroke()
            for i in range(n):
                X=228+(i%5)*156; Y=560+(i//5)*230; p=eo(u,.05+i*.045,.2+i*.045); ram(c,MUT,.35,3); rr(c,X-62,Y-86,124,172,12); c.stroke()
                if p<=0: continue
                if i in zle: q=eo(u,.05+i*.045,.5+i*.045); ram(c,RED,p,15); r=40*(2-q); c.move_to(X-r,Y-r); c.line_to(X+r,Y+r); c.move_to(X+r,Y-r); c.line_to(X-r,Y+r); c.stroke()
                else: ram(c,GL,p,13); c.move_to(X-36,Y+2); c.line_to(X-10,Y+30); c.line_to(X+38,Y-32); c.stroke()
        f.add(g,28,.5); return f.im
    return s
def mysl(L,col=RED,butelka=True):
    def s(t,u,d):
        f=tlo('c'); f.people(lambda c: sit(c,300,FL,560,1,(400,FL-190),head=.75+.03*sin(t*2)),GL,1.)
        if butelka: but(f,840,850,95,32,1030,t)
        def g(c):
            chmura(c,540,560,430,215,390,800,col); n=len(L)
            for i,(w,a) in enumerate(L): p=eo(t,a-.05,a+.15); tx(c,w,540,560+(i-(n-1)/2)*118+42,104,TXT if i<n-1 else GL,p,0,720)
        f.add(g,26,.45); return f.im
    return s
def domino(t,u,d):
    f=tlo('w'); n=9
    def g(c):
        for i in range(n):
            a=ss(u,.5+i*.22,.95+i*.22)*1.12; h=200+i*52; x=80+i*90; w=26
            if i==n-1: a=min(a,.25)
            c.save(); c.translate(x+w,FL); c.rotate(a if i<n-1 else a); c.rectangle(-w,-h*.86,w,h*.86); c.set_source_rgba(.05,.05,.05,.9); c.fill_preserve(); ram_=RED if a>.1 else GL; c.set_source_rgba(*ram_,1); c.set_line_width(5); c.stroke(); c.restore()
        p=eo(u,0,.3); tx(c,"1 POTKNIĘCIE",70,430,84,GL,p,-1); q=eo(u,1.9,2.2); tx(c,"TYGODNIE PICIA",1010,560,84,RED,q,1)
    f.add(g,26,.5); return f.im
def teraz(a_):
    def s(t,u,d):
        f=tlo('w',0)
        def g(c):
            z=1+.06*max(0,sin(t*8)); ram(c,GL,1,10); c.arc(540,650,250*z,0,7); c.stroke(); tx(c,"TERAZ",540,715,190)
            p=eo(t,a_,a_+.2); tx(c,"PONIEDZIAŁEK",540,1130,120,MUT,p); q=eo(t,a_+.25,a_+.6); ram(c,RED,p,14); c.move_to(190,1095); c.line_to(190+700*q,1085); 
            if q>0: c.stroke()
        f.add(g,34,.6); return f.im
    return s
def kartka(L,serce=False):
    def s(t,u,d):
        f=tlo('w',0)
        def g(c):
            c.translate(540,750); c.rotate(-.04); rr(c,-340,-430,680,860,16); c.set_source_rgba(.06,.055,.045,1); c.fill_preserve(); ram(c,GL,1,6); rr(c,-340,-430,680,860,16); c.stroke()
            for i in range(6): ram(c,MUT,.35,3); c.move_to(-280,-210+i*112); c.line_to(280,-210+i*112); c.stroke()
            ex,ey=-280,-215
            for i,(w,a,dl) in enumerate(L):
                p=cl((t-a)/dl); font(c,"Cardo",112,it=True); wd=tw(c,w); sk=min(1,560/wd); y=-225+i*(224 if len(L)<3 else 168); c.save(); c.rectangle(-290,y-130,wd*sk*p+12,190); c.clip(); font(c,"Cardo",112*sk,it=True); c.set_source_rgba(*TXT,1); text(c,w,-280,y,0,-1); c.restore()
                if p>0: ex,ey=-280+wd*sk*p,y
            if serce:
                z=1+.07*sin(t*7); c.save(); c.translate(190,300); c.scale(z,z); ram(c,GL,eo(u,.2,.5),9); c.move_to(0,55); c.curve_to(-120,-20,-60,-95,0,-35); c.curve_to(60,-95,120,-20,0,55); c.stroke(); c.restore()
            ram(c,GL,1,16); c.move_to(ex+14,ey-10); c.line_to(ex+100,ey-170); c.stroke()
        f.add(g,30,.45); return f.im
    return s
def dobutelki(t,u,d):
    f=tlo('w'); p=cl(u/d); but(f,840,560,165,56,860,t); idz(f,lerp(110,560,p),520,u*7,1,GL,1,2.5); return f.im
def nieplan(t0,t1):
    def s(t,u,d):
        f=tlo('w',0)
        def g(c):
            p=eo(t,t0,t0+.2); tx(c,"POSTANOWIENIE",540,560,150,TXT,p); q=eo(t,t0+.7,t0+1.); r=.5+.5*q; ram(c,RED,q,20)
            if q>0: [ (c.move_to(540-120*r,y+44*0),c.line_to(540+120*r,y)) for y in (700,765)]; c.stroke(); c.move_to(580,640); c.line_to(500,825); c.stroke()
            k=eo(t,t1,t1+.2); tx(c,"PLAN",540,1090+30*(1-k),240,GL,k)
        f.add(g,34,.5); return f.im
    return s
def gora(t,u,d):
    f=tlo('c'); z=lerp(1,1.07,u/d)
    def g(c):
        c.translate(620,FL); c.scale(z*.8,z*.8); g_=cairo.LinearGradient(0,-880,0,0); g_.add_color_stop_rgba(0,.5,.38,.1,.5); g_.add_color_stop_rgba(1,.05,.04,.02,.2)
        c.move_to(-420,0); c.line_to(-250,-330); c.line_to(-170,-300); c.line_to(20,-850); c.line_to(130,-620); c.line_to(190,-660); c.line_to(480,0); c.close_path(); c.set_source(g_); c.fill_preserve(); ram(c,GL,1,6) if 0 else None; c.set_source_rgba(*GL,1); c.set_line_width(6); c.set_line_join(1); c.stroke()
        c.move_to(20,-850); c.line_to(20,-960); c.stroke(); c.move_to(20,-960); c.line_to(110,-930); c.line_to(20,-900); c.stroke()
    f.add(g,34,.5); f.add(lambda c: tx(c,"DO KOŃCA ŻYCIA",560,330,96,MUT,eo(u,.6,.9)),20,.3); stoj(f,140,250,lean=-1.5); return f.im
def licznik(t,u,d):
    f=tlo('w',0); p=ss(u,.05,.95)
    def g(c): ram(c,MUT,.3,22); c.arc(540,740,330,0,7); c.stroke(); ram(c,GL,1,26); c.arc(540,740,330,-pi/2,-pi/2+2*pi*p); c.stroke(); tx(c,str(max(1,round(30*p))),540,850,330,GL); tx(c,"DNI",540,975,96,TXT)
    f.add(g,44,.6); return f.im
def rodzina(t,u,d):
    f=tlo('c'); a=.55+.45*sin(t*3)
    for x,h in ((640,560),(800,590),(945,400)): stoj(f,x+u*8,h,MUT,.5,lean=1.5)
    f.im=cv2.add(f.im,cv2.convertScaleAbs(R.radial(250,930,560,(.75,.52,.12)),alpha=.45+.25*a)); stoj(f,250,600,GL,1.,hands=((-1,None),(1,(250+100,FL-330))))
    f.add(lambda c: [tx(c,"?",x,y,90+10*sin(t*4+x),MUT,eo(u,.7+i*.25,.95+i*.25)) for i,(x,y) in enumerate(((650,590),(815,560),(955,745)))],20,.4); return f.im
def cien(t,u,d):
    f=tlo('c'); p=ss(u,.2,1.2)
    f.people(lambda c: fig(c,540+190*p,FL,560+240*p,lean=2),RED,.65); stoj(f,400,540,GL,1.,lean=-1)
    f.add(lambda c:(tx(c,"DZIŚ",330,610,84,GL,eo(u,0,.2)),tx(c,"KIEDYŚ",760,370,84,RED,p)),22,.4); return f.im
def etykiety(L,x0=540,h=720):
    def s(t,u,d):
        f=tlo('w'); kl=1+.06*sum(1 for *_,a in L if t>a); f.people(lambda c: fig(c,x0,FL,h,lean=.8*sin(t*2)),GL,1.)
        def g(c):
            for i,(w,x,y,r,a) in enumerate(L):
                p=eo(t,a,a+.18)
                if p<=0: continue
                c.save(); c.translate(x,y); c.rotate(r+.02*sin(t*3+i)); z=1+.8*(1-p); c.scale(z,z); font(c,"Anton",78); q=tw(c,w,1); rr(c,-q/2-60,-62,q+96,112,14); c.set_source_rgba(.17,.04,.03,.97*p); c.fill_preserve(); c.set_source_rgba(*RED,p); c.set_line_width(5); c.stroke(); c.new_path(); c.arc(-q/2-34,-6,9,0,7); c.stroke(); tx(c,w,8,24,78,TXT,p); c.restore()
        f.over(g); return f.im
    return s
def mechanizm(t,u,d):
    f=tlo('w',0)
    def zab(c,x,y,r,n,a,col):
        c.save(); c.translate(x,y); c.rotate(a); ram(c,col,1,7)
        for i in range(n):
            b=2*pi/n; q=i*b; [c.line_to(R_*cos(q+k*b),R_*sin(q+k*b)) for k,R_ in ((0,r),(.18,r*1.2),(.42,r*1.2),(.6,r))]
        c.close_path(); c.stroke(); c.new_path(); c.arc(0,0,r*.38,0,7); c.stroke(); c.restore()
    def g(c):
        ram(c,TXT,.9,8); c.move_to(420,1235); c.curve_to(420,1130,430,1090,380,1040); c.curve_to(210,900,200,420,560,360); c.curve_to(860,330,920,560,890,700); c.line_to(960,850); c.curve_to(965,880,940,890,890,890); c.curve_to(890,1010,880,1060,760,1050); c.line_to(735,1235); c.stroke()
        a=t*1.5; zab(c,480,640,120,12,a,GL); zab(c,700,585,84,9,-a*12/9+.2,AMB); zab(c,650,800,98,10,-a*1.2+.1,GL)
    f.add(g,36,.55); return f.im
def szczyt(t,u,d):
    f=tlo('w'); p=ss(u,0,1.4); b=sin(t*3)*.045*ss(u,1.8,3); 
    def bt(c): c.translate(540,FL); c.rotate(b); c.translate(-540,-FL); liquid(c,540,640,FL,200,68,900,t); glass(c,540,640,FL,200,68)
    f.add(bt,44,.55); x=540-sin(b)*600; f.people(lambda c: fig(c,x,lerp(FL-300,636,p)+4,330,hands=((-1,(x-58,lerp(900,430,p)-60)),(1,(x+58,lerp(900,430,p)-60)))),GL,p); return f.im
def piwa(t,u,d):
    f=tlo('w',0); n=1+int(max(0,(u-.75)/.14)); P=[(540,900)]+[(200+(i%4)*227,520+(i//4)*330) for i in range(12)]
    def g(c):
        for i,(x,y) in enumerate(P[:1] if n<2 else P[1:n+1]):
            z=1.75 if n<2 else .85; c.save(); c.translate(x,y); c.scale(z,z); col=GL if n<4 else RED if i>3 else GL
            c.new_path(); c.move_to(-62,-120); c.line_to(-50,110); c.line_to(50,110); c.line_to(62,-120); c.close_path(); c.save(); c.clip(); lg=cairo.LinearGradient(0,-80,0,110); lg.add_color_stop_rgba(0,.95,.62,.12,.85); lg.add_color_stop_rgba(1,.5,.25,.02,.9); c.rectangle(-70,-80,140,200); c.set_source(lg); c.fill(); c.rectangle(-70,-120,140,42); c.set_source_rgba(.96,.94,.88,.95); c.fill(); c.restore()
            ram(c,col,1,6); c.move_to(-62,-120); c.line_to(-50,110); c.line_to(50,110); c.line_to(62,-120); c.stroke(); c.restore()
    f.add(g,30,.5); f.add(lambda c: tx(c,"1" if n<2 else str(n)+("…" if n>11 else ""),540,330,170,GL if n<4 else RED),30,.5); return f.im
def inni(t,u,d):
    f=tlo('w')
    for r,(h,y) in enumerate(((430,FL-110),(500,FL-45))):
        for x in range(90+r*60,1060,150): stoj(f,x,h,MUT,.4,y=y)
    stoj(f,540,570,GL,1.); f.add(lambda c:(ram(c,GL,.8,5),c.move_to(540,470),c.line_to(540,590),c.stroke(),c.move_to(515,560),c.line_to(540,595),c.line_to(565,560),c.stroke(),tx(c,"JA?",540,440,110,GL,eo(u,.1,.3))),26,.5); return f.im
def boli(t,u,d):
    f=tlo('r',0); z=1+.09*max(0,sin(t*7)); p=ss(u,.1,.7)
    def g(c):
        c.translate(540,740); c.scale(3.6*z,3.6*z)
        for s_ in (-1,1):
            c.save(); c.translate(s_*9*p,0); c.rotate(s_*.07*p); ram(c,RED,1,4); c.move_to(0,72)
            c.curve_to(s_*130,-10,s_*70,-105,0,-42); c.line_to(14,-18); c.line_to(-10,8); c.line_to(10,34); c.close_path(); c.set_source_rgba(.35,.06,.05,.8); c.fill_preserve(); c.set_source_rgba(*RED,1); c.stroke(); c.restore()
    f.add(g,50,.6); return f.im
def karmi(slowo,sz=84):
    def s(t,u,d):
        f=tlo('w'); lv=lerp(1150,800,ss(u,0,d)); but(f,540,560,240,95,lv,t)
        def g(c):
            for i in range(2):
                p=(u*.7+i*.5)%1; tx(c,slowo,540,300+p*290,sz*(1-.45*p),RED,min(1,p*6)*(1-ss(p,.8,1)))
        f.add(g,24,.5); return f.im
    return s
def kurczy(t,u,d):
    f=tlo('c'); p=ss(u,0,d*.85); h=lerp(780,260,p); f.people(lambda c: fig(c,540,FL,h,lean=1.5*p),GL,lerp(1,.6,p))
    def g(c):
        c.move_to(495,240); c.line_to(585,240); c.line_to(lerp(980,680,p),FL); c.line_to(lerp(100,400,p),FL); c.close_path(); c.set_source_rgba(1,.85,.5,.12); c.fill()
    f.add(g,40,.5); return f.im
def wir(L):
    def s(t,u,d):
        f=tlo('c'); f.people(lambda c: sit(c,500,FL,560,1,(600,FL-190),head=.9),GL,1.)
        def g(c):
            for i,w in enumerate(L):
                a=u*.9+i*2*pi/len(L); p=eo(u,i*.25,.3+i*.25); q=.5+.5*sin(a); tx(c,w,540+330*cos(a),700+190*sin(a)-60,46+34*q,RED if i%2 else TXT,p*(.35+.65*q),0,430)
        f.add(g,22,.4); return f.im
    return s
def zegar(kon=None):
    def s(t,u,d):
        f=tlo('c'); 
        def g(c):
            ram(c,GL,1,9); c.arc(620,600,270,0,7); c.stroke()
            for i in range(12): a=i*pi/6; c.move_to(620+232*cos(a),600+232*sin(a)); c.line_to(620+(200 if i%3 else 180)*cos(a),600+(200 if i%3 else 180)*sin(a)); c.stroke()
            a=u*5-pi/2; ram(c,TXT,1,11); c.move_to(620,600); c.line_to(620+185*cos(a),600+185*sin(a)); c.stroke(); a=u*.42-pi/2+1; ram(c,TXT,1,15); c.move_to(620,600); c.line_to(620+115*cos(a),600+115*sin(a)); c.stroke()
            if kon: tx(c,kon[0],620,1040,104,RED,eo(t,kon[1],kon[1]+.2),0,760)
        f.add(g,34,.5); f.people(lambda c: sit(c,170,FL,400,1,(240,FL-140),head=.8),GL,1.); return f.im
    return s
def ogien(t,u,d):
    f=tlo('r'); k=lerp(.45,1.1,ss(u,0,d))
    def g(c):
        for j,(s_,col) in enumerate(((1,(.95,.30,.10)),(.66,(1,.60,.12)),(.36,(1,.86,.45)))):
            c.save(); c.translate(540,FL); c.scale(s_*k*2.3,s_*k*2.3*(1+.06*sin(t*13+j))); w=16*sin(t*9+j*2); c.move_to(0,0); c.curve_to(-150,-20,-130,-170,-60,-230); c.curve_to(-60,-180,-30,-170,-20,-190); c.curve_to(-40,-270,w,-330,w*1.6,-370); c.curve_to(30,-290,110,-240,90,-160); c.curve_to(120,-180,115,-210,112,-225); c.curve_to(170,-120,130,-10,0,0); c.close_path(); c.set_source_rgba(*col,.85); c.fill(); c.restore()
    f.add(g,60,.6)
    def h(c): p=(u*.8)%1; tx(c,"BEZNADZIEJA",540,lerp(300,430,p),92,TXT,sin(p*pi))
    f.over(h); return f.im
def slonce(n=1,start=0.):
    def s(t,u,d):
        g_=ss(u,0,d*.8); f=Fr(cv2.addWeighted(cv2.add(BASE,COLD),1-g_,cv2.add(cv2.add(BASE,WARM),R.SUN),g_,0))
        def sun(c):
            y=lerp(1330,800,g_); c.save(); c.rectangle(0,0,W,FL); c.clip(); c.arc(780,y,150,0,7); c.set_source_rgba(1,.80,.32,.35+.6*g_); c.fill()
            ram(c,(1,.8,.32),.75*g_,8)
            for i in range(12): a=i*pi/6+t*.12; r=235+18*sin(t*3+i); c.move_to(780+185*cos(a),y+185*sin(a)); c.line_to(780+r*cos(a),y+r*sin(a)); c.stroke()
            c.restore(); c.rectangle(0,FL,W,3); c.set_source_rgba(*GOLD,.7); c.fill()
        f.add(sun,80,.8)
        for i in range(n): idz(f,lerp(150,560,u/d)-i*150,540-(i%2)*50,u*7+i,1)
        return f.im
    return s
def przelacznik(t_on,nap="TRIGGER"):
    def s(t,u,d):
        on=eo(t,t_on,t_on+.15); f=tlo('r' if on>.5 else 'c',0)
        def g(c):
            rr(c,390,480,300,520,40); c.set_source_rgba(.06,.06,.06,1); c.fill_preserve(); c.set_source_rgba(*(RED if on>.5 else MUT),1); c.set_line_width(9); c.stroke(); y=lerp(760,520,on); rr(c,430,y,220,200,24); c.set_source_rgba(*(RED if on>.5 else (.3,.3,.3)),.9); c.fill(); tx(c,nap,540,1150,130,RED if on>.5 else MUT)
            if on>0:
                q=eo(t,t_on,t_on+.5); ram(c,RED,1-q*.6,8)
                for i in (0,1,5,6,7,8,9,10,11): a=i*pi/6; c.move_to(540+(330+90*q)*cos(a),740+(330+90*q)*sin(a)); c.line_to(540+(380+110*q)*cos(a),740+(380+110*q)*sin(a)); c.stroke()
        f.add(g,40,.6); return f.im
    return s
def kusi(t,u,d):
    f=tlo('c'); a=.5+.5*sin(t*5); f.im=cv2.add(f.im,cv2.convertScaleAbs(R.radial(780,900,560,(.75,.42,.08)),alpha=.35+.35*a)); but(f,780,620,165,56,860,t); p=ss(u,.4,d)
    f.people(lambda c: sit(c,260,FL,620,1,(lerp(390,560,p),lerp(FL-190,960,p)),head=lerp(.5,.1,p)),GL,1.); return f.im
def impreza(t,u,d):
    f=tlo('w')
    for i,x in enumerate((400,560,720,880)):
        h=560-(i%2)*30; y=FL-40; q=h/100; b=8*sin(t*5+i); hx,hy=x+17*q*(1 if i%2 else -1),y-92*q+b; f.people(lambda c: fig(c,x,y,h,hands=((-1,(hx,hy)),(1,None)) if i%2==0 else ((-1,None),(1,(hx,hy)))),AMB,.75)
        f.add(lambda c:(ram(c,GL,1,4),c.move_to(hx-20,hy-62),c.line_to(hx-15,hy-6),c.line_to(hx+15,hy-6),c.line_to(hx+20,hy-62),c.stroke(),c.rectangle(hx-17,hy-40,34,32),c.set_source_rgba(.95,.6,.12,.9),c.fill()),18,.6)
    stoj(f,150,520,GL,1.,lean=-2); f.add(lambda c: tx(c,"A JA?",170,600,100,GL,eo(u,.5,.8)),22,.4); return f.im
def samotny(t,u,d):
    f=tlo('c',.35)
    for i,x in enumerate((90,235,850,1000)): X=x+(-1 if x<500 else 1)*u*20; stoj(f,X,560+(i%2)*34,MUT,.42,y=FL-70,lean=(-1.5 if x<500 else 1.5))
    def sn(c): g=cairo.LinearGradient(0,300,0,FL); g.add_color_stop_rgba(0,1,.85,.5,.34); g.add_color_stop_rgba(1,1,.8,.4,.04); c.move_to(500,300); c.line_to(580,300); c.line_to(790,FL); c.line_to(290,FL); c.close_path(); c.set_source(g); c.fill()
    f.add(sn,40,.5); f.people(lambda c: sit(c,520,FL,500,1,(610,FL-175),head=.85),GL,1.); return f.im
def wybor(t,u,d):
    f=tlo('w'); but(f,540,700,130,44,930,t); f.add(lambda c: tx(c,"WYPIJĘ?",540,480,150,TXT,eo(u,.05,.25)),24,.4); return f.im
def magnes(t,u,d):
    f=tlo('w'); but(f,840,560,165,56,860,t); p=ss(u,0,d); x=lerp(230,330,p)
    def g(c):
        for i in range(4): q=(u*1.1+i*.25)%1; ram(c,GL,sin(q*pi)*.9,6); r=130+q*330; c.arc(840,880,r,pi*.86,pi*1.14); c.stroke()
        tx(c,"CHCĘ?",400,440,150,GL,eo(u,.5,.7))
    f.add(g,24,.5); stoj(f,x,560,lean=6+9*p,feet=(-14,-4),hands=((-1,(x+130+50*p,FL-330)),(1,(x+150+60*p,FL-370)))); return f.im
def ogrom(t,u,d):
    z=lerp(.55,1.0,ss(u,0,d)); f=tlo('w'); but(f,650,FL-1010*z,300*z,100*z,FL-560*z,t); stoj(f,150,250,GL,1.,lean=-2.5,hands=((-1,None),(1,(150+36,FL-175)))); return f.im
def wstaje(t0,t1):
    def s(t,u,d):
        f=tlo('w'); p=ss(t,t0,t0+.45)*(1-ss(t,t1,t1+.8)); w=1-ss(t,t0-.1,t0+.1); x=lerp(150,350,cl(u/max(.1,t0-t+u))); 
        def g(c):
            c.save(); c.translate(x+60*p,FL); c.rotate(p*1.42); s_=sin(u*7)*14*w; c.translate(0,-26*p); hands=((-1,(-68+s_,-250-90*p)),(1,(70-s_,-250-150*p))); up=ss(t,t1+.7,t1+1.1); hands=((-1,(-68+s_-20*up,-250-90*p-330*up)),(1,(70-s_+20*up,-250-150*p-330*up))); fig(c,0,0,540,hands=hands,feet=(-4-s_,4+s_)); c.new_sub_path(); c.restore()
        f.people(g,GL,1.); f.add(lambda c:(c.new_path(),c.move_to(410,FL),c.curve_to(415,FL-50,480,FL-50,490,FL),c.set_source_rgba(*GL,.9),c.set_line_width(5),c.stroke()),18,.5); return f.im
    return s
def razem(L):
    def s(t,u,d):
        f=tlo('w'); X=[540,350,730,175,905]; H=[560,540,520,570,545]
        for i,x in enumerate(X):
            p=ss(t,L[i],L[i]+.45)
            if p<=0: continue
            xx=x+(1-p)*(-420 if x<540 else 420); q=H[i]/100; f.people(lambda c: fig(c,xx,FL,H[i],hands=((-1,(xx-95,FL-270)),(1,(xx+95,FL-270)))),GL,1. if i==0 else .85)
        return f.im
    return s
