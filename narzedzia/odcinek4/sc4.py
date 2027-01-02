from sc3 import *
import sc as _s, sc2 as _s2b
limb=R.limb
NIEB=(.45,.62,.95)
KS=None
def dom(c,x,y,w,h,col=GL,a=1,lw=6):
    P(c,col,a,lw); c.move_to(x-w/2,y); c.line_to(x-w/2,y-h*.58); c.line_to(x,y-h); c.line_to(x+w/2,y-h*.58); c.line_to(x+w/2,y); c.close_path(); c.stroke()
def klucz(c,x,y,s,col=GL,a=1):
    """ostrze w prawo, koniec w (x,y)"""
    c.save(); c.translate(x,y); c.scale(s,s); P(c,col,a,16); c.move_to(-170,0); c.line_to(-8,0); c.stroke(); c.set_line_width(13); c.move_to(-36,0); c.line_to(-36,30); c.move_to(-66,0); c.line_to(-66,24); c.stroke(); c.new_path(); c.arc(-222,0,50,0,7); c.set_line_width(16); c.stroke(); c.restore()
def zegarek(c,x,y,r,g_,m,col=GL,a=1):
    P(c,col,a,7); c.arc(x,y,r,0,7); c.stroke()
    for i in range(12): q=i*pi/6; c.move_to(x+r*.82*cos(q),y+r*.82*sin(q)); c.line_to(x+r*.9*cos(q),y+r*.9*sin(q))
    c.set_line_width(4); c.stroke(); A=(g_%12+m/60)*pi/6-pi/2; B=m*pi/30-pi/2; P(c,TXT,a,9); c.move_to(x,y); c.line_to(x+r*.5*cos(A),y+r*.5*sin(A)); c.stroke(); c.set_line_width(6); c.move_to(x,y); c.line_to(x+r*.74*cos(B),y+r*.74*sin(B)); c.stroke()
def zamek(u,d,C,kon=False):
    """klucz szuka dziurki"""
    f=tlo('c',0); a,b,e=C[0],C[1],C[2]; X,Y=1230,600
    def t(c):
        p=eo(u,0,.4); rr(c,X-150,Y-300,300,600,40); c.set_source_rgba(.075,.07,.065,p); c.fill_preserve(); c.set_source_rgba(*GL,.9*p); c.set_line_width(7); c.stroke()
        rr(c,X-50,Y-235,420,62,31); c.set_source_rgba(.12,.105,.08,p); c.fill_preserve(); c.set_source_rgba(*GL,.9*p); c.set_line_width(6); c.stroke()
        c.new_path(); c.arc(X,Y+60,66,0,7); c.set_source_rgba(.03,.03,.03,p); c.fill_preserve(); c.set_source_rgba(*GL,p); c.set_line_width(6); c.stroke(); c.new_path(); c.arc(X,Y+46,19,0,7); c.fill(); c.move_to(X-9,Y+50); c.line_to(X+9,Y+50); c.line_to(X+15,Y+98); c.line_to(X-15,Y+98); c.close_path(); c.set_source_rgba(*GL,.95*p); c.fill()
        q=ss(u,b-.2,b+.5); z=ss(u,d-1.0,d-.5) if kon else 0; am=(1-z)*(1 if u>e-.6 else .5)
        dx=-62+26*sin(u*5.2)*am+62*z; dy=(58*sin(u*3.1+.6)+20*sin(u*8.3))*am; klucz(c,lerp(-200,X+dx,q),Y+60+dy,1.5,GL,q)
        k=eo(u,a-.15,a+.25); zegarek(c,330,330,130,2,0,GL,k); tx(c,"2:00",330,590,120,TXT,k)
    f.add(t,30,.45); return fin(f)
def zamek2(u,d,C): return zamek(u,d,[.1,.2,.6])
def lezy(c,x,y,s=1.,d=1):
    """lezaca postac, glowa z lewej (d=1)"""
    c.new_sub_path(); c.arc(x,y-32*s,34*s,0,7); c.close_path(); limb(c,x+d*52*s,y-18*s,x+d*230*s,y-22*s,30*s,38*s); limb(c,x+d*225*s,y-22*s,x+d*345*s,y-44*s,34*s,24*s); limb(c,x+d*345*s,y-44*s,x+d*470*s,y-10*s,24*s,15*s)
def pokoj(u,d,C,ranek=False):
    """noc: lezy i nasluchuje, swiatlo pod drzwiami"""
    f=tlo('w' if ranek else 'c',.25)
    def s(c):
        k=(.65+.35*sin(u*2.2)) if not ranek else 0; x=1420
        if ranek:
            q=eo(u,0,1.2); gr=cairo.LinearGradient(1500,200,500,FL); gr.add_color_stop_rgba(0,1,.82,.45,.42*q); gr.add_color_stop_rgba(1,1,.7,.3,0); c.move_to(1360,230); c.line_to(1640,230); c.line_to(1100,H); c.line_to(240,H); c.close_path(); c.set_source(gr); c.fill(); rr(c,1360,200,280,330,8); c.set_source_rgba(1,.86,.55,.85*q); c.fill(); P(c,INK,1,10); c.move_to(1500,200); c.line_to(1500,530); c.move_to(1360,365); c.line_to(1640,365); c.stroke()
        else:
            gr=cairo.LinearGradient(0,FL-6,0,H); gr.add_color_stop_rgba(0,1,.80,.35,.75*k); gr.add_color_stop_rgba(1,1,.7,.2,0); c.move_to(x,FL); c.line_to(x+290,FL); c.line_to(x+420,H); c.line_to(x-240,H); c.close_path(); c.set_source(gr); c.fill(); P(c,GL,.9,7); c.rectangle(x,FL-540,290,540); c.stroke(); c.rectangle(x,FL-9,290,9); c.set_source_rgba(1,.85,.45,1); c.fill(); c.arc(x+36,FL-270,12,0,7); c.set_source_rgba(*GL,1); c.fill()
        P(c,GL,.9,8); c.move_to(240,FL-250); c.line_to(240,FL); c.move_to(240,FL-90); c.line_to(1010,FL-90); c.line_to(1010,FL); c.move_to(1010,FL-90); c.line_to(1010,FL-170); c.stroke(); rr(c,262,FL-132,170,40,18); c.set_source_rgba(*MUT,.55); c.fill()
    f.add(s,34,.45); b=3*sin(u*1.6); f.people(lambda c: lezy(c,350,FL-128),GL,1)
    def o(c):
        gr=(.17,.13,.07) if ranek else (.10,.11,.14); c.move_to(450,FL-92); c.curve_to(470,FL-215-b,620,FL-222-b,820,FL-205); c.curve_to(930,FL-195,985,FL-150,990,FL-92); c.close_path(); c.set_source_rgba(*gr,1); c.fill_preserve(); c.set_source_rgba(*GL,.9); c.set_line_width(6); c.stroke()
        if not ranek: q=1-abs(sin(u*.9))**24; c.new_path(); c.save(); c.translate(360,FL-164); c.scale(1,max(.12,q)); c.arc(0,0,8,0,7); c.restore(); c.set_source_rgba(*TXT,1); c.fill()
        else: P(c,TXT,.9,5); c.arc(360,FL-168,10,.3,2.8); c.stroke(); [tx(c,"z",400+i*48+10*sin(u*1.3+i),FL-225-i*58-((u*16)%20),50+i*16,GL,.75-.15*i) for i in range(3)]
        L=(("MOŻESZ NAPRAWDĘ SPAĆ",GL),("RANO WIESZ, CO POWIEDZIEĆ",TXT)) if ranek else (("WE WŁASNYM DOMU",TXT),("PRZED WŁASNYM DZIECKIEM",GL))
        for i,(w,k) in enumerate(L): wj(c,w,90,170+i*112,92,k,eo(u,C[i],C[i]+.3),-1,mx=1200)
    f.add(o,22,.35); return fin(f)
def ranek(u,d,C): return pokoj(u,d,C,True)
def moneta(c,x,y,r,a=1,zn="zł"):
    c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(.30,.21,.04,a); c.fill_preserve(); c.set_source_rgba(*GL,a); c.set_line_width(max(3,r*.13)); c.stroke(); tx(c,zn,x,y+r*.32,r*.85,GL,a,sp=0)
def rachunek(u,d,C):
    """mieszka 0, je 0, reszta idzie na butelke"""
    f=tlo('w',0); a,b,e,k=C[:4]
    def t(c):
        for i,(s,v,tt,col) in enumerate((("MIESZKA U CIEBIE","PŁACI 0 ZŁ",a,TXT),("JE U CIEBIE","PŁACI 0 ZŁ",b,TXT),("ZAROBI ALBO POŻYCZY","ZOSTAJE MU",e,GL))):
            p=eo(u,tt,tt+.35); y=230+i*190; box(c,120,y,960,156,GL if i==2 else MUT,.13*p,(.9 if i==2 else .35)*p); tx(c,s,165,y+102,64,col,p,-1,mx=560); tx(c,v,1040,y+112,66,RED if i<2 else GL,eo(u,tt+.5,tt+.8),1,mx=380)
        q=ss(u,e,e+.5); butelka(c,1480,860,600,GL,q,.12+.66*ss(u,e+.4,k+.5))
        for i in range(9):
            z=(u-e-.5-i*.42)/.75
            if 0<z<1: X=lerp(1080,1480,z); Y=lerp(690,262,z)-210*sin(z*pi)*.6+0; moneta(c,X,Y,38*(1-.45*z),1)
        wj(c,"KTOŚ TO PICIE FINANSUJE",120,930,96,GL,eo(u,k,k+.35),-1,mx=1100)
    f.add(t,26,.35); return fin(f)
def krystyna(u,d,C):
    """63, syn 34 z walizka, dwa tygodnie -> rok"""
    f=tlo('w'); a,b,e,g_,h_=C[:5]; f.people(lambda c: fig(c,520,FL,400),GL,eo(u,0,.4)); q=ss(u,e-.4,e+1.2)
    f.add(lambda c:(dom(c,620,FL,820,590,MUT,.45*eo(u,0,.5),6)),0)
    if u>b-.3:
        x=lerp(1750,820,q) if u>e-.4 else 1750; k=eo(u,b-.3,b+.1); o=_s.FL; idz(f,x,500,u*7*(0<q<1),1 if 0<q<1 else 0,AMB,k,None if q<1 else None)
        f.add(lambda c:(rr(c,x+62,FL-150,120,150,12),c.set_source_rgba(.10,.07,.03,k),c.fill_preserve(),c.set_source_rgba(*AMB,k),c.set_line_width(6),c.stroke(),rr(c,x+98,FL-176,48,30,8),c.stroke()),10,.3)
    def t(c):
        z=1-ss(u,e-.1,e+.2); wj(c,"KRYSTYNA, 63",140,170,110,GL,eo(u,a,a+.3)*z,-1); wj(c,"TOMEK, 34",1780,170,110,AMB,eo(u,b,b+.3)*z,1)
        r=ss(u,h_-.1,h_+.15); p=eo(u,g_,g_+.3); wj(c,"„NA DWA TYGODNIE”",W/2,170,120,TXT,p,mx=1200)
        if r>0: w_=900*r; c.rectangle(W/2-450,126,w_,14); c.set_source_rgba(*RED,1); c.fill(); wj(c,"TO BYŁO W ZESZŁYM ROKU",W/2+330,330,92,RED,eo(u,h_,h_+.3),mx=900)
    f.add(t,24,.4); return fin(f)
def cicho(u,d,C):
    """Tomek spi, ona na palcach"""
    f=tlo('w'); a,b,e,g_=C[:4]
    def l(c):
        P(c,AMB,.9,8); c.move_to(1000,FL-210); c.line_to(1000,FL); c.move_to(1000,FL-80); c.line_to(1800,FL-80); c.line_to(1800,FL); c.stroke()
        for i in range(4): z=((u*.45+i*.25)%1); tx(c,"Z",1190+i*12+150*z,FL-240-240*z,50+70*z,AMB,(1-z)*.9)
        zegarek(c,1640,300,96,10+u*.10,55*min(1,u/2.2),GL,eo(u,a-.2,a+.2))
    f.add(l,26,.4); f.people(lambda c: lezy(c,1100,FL-112,1.25),AMB,1)
    if u>b-.5:
        q=cl((u-b+.5)/(d-b+.5)); x=lerp(120,760,q); ph=u*3.2; h=390; n=h/100; y=FL-20-12*abs(sin(ph)); k=eo(u,b-.5,b-.1); s_=sin(ph)*9
        f.people(lambda c: fig(c,x,y,h,hands=((-1,(x-24*n,y-58*n)),(1,(x+25*n,y-60*n))),lean=3,feet=(-4-s_,4+s_)),GL,k)
    def t(c): z=1-ss(u,e-.25,e); wj(c,"CII…",430,330,150,GL,eo(u,b,b+.3)*z); wj(c,"34 LATA, DWA METRY WZROSTU",W/2-60,160,92,TXT,eo(u,e,e+.3),mx=1300); wj(c,"CISZA JAK PRZY NIEMOWLAKU",W/2-60,270,92,GL,eo(u,g_,g_+.3),mx=1300)
    f.add(t,24,.4); return fin(f)
def serce_(c,x,y,s,col,a,pel=True):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(0,40); c.curve_to(-70,-10,-50,-60,-20,-55); c.curve_to(-8,-53,0,-42,0,-34); c.curve_to(0,-42,8,-53,20,-55); c.curve_to(50,-60,70,-10,0,40); c.close_path(); c.restore(); c.set_source_rgba(*col,a); c.fill() if pel else (c.set_line_width(6),c.stroke())
def serce(u,d,C):
    """kto w domu ma najmieksze serce"""
    f=tlo('w'); a,b=C[0],C[1]; X=[560,900,1240]; HH=[430,400,300]
    for i in range(3): f.people(lambda c,i=i: fig(c,X[i],FL,HH[i]),GL if i==1 else MUT,1 if i==1 or u<a else .6)
    k=ss(u,a,a+.35)
    def t(c):
        for i in range(3): y=FL-HH[i]*.66; pu=1+.09*max(0,sin(u*6)) if i==1 else 1; serce_(c,X[i],y,(.62+.5*k if i==1 else .5)*pu,(1,.45,.30) if i==1 else MUT,1 if i==1 and u>a else .55)
        if k>0:
            for j in range(3): r=60+((u*90+j*70)%210); c.new_path(); c.arc(900,FL-264,r,0,7); c.set_source_rgba(1,.5,.3,.5*k*(1-r/270)); c.set_line_width(6); c.stroke()
        wj(c,"KTO MA NAJMIĘKSZE SERCE?",W/2,170,110,GL,eo(u,a-.5,a-.1)); q=eo(u,b,b+.3); tx(c,"ON TO PO PROSTU CZUJE",W/2,290,76,TXT,q)
    f.add(t,26,.4)
    x=lerp(1800,1560,ss(u,.2,1.5)); f.people(lambda c: fig(c,x,FL,490,hands=((-1,(x-lerp(60,185,k),FL-lerp(220,300,k))),(1,None)),lean=-2),AMB,1); return fin(f)
def codruga(u,d,C):
    f=tlo('w'); a,b=C[0],C[1]
    for i in range(10):
        x=210+i*166; on=i%2==0; q=eo(u,a+i*.05,a+.3+i*.05); f.people(lambda c,x=x: fig(c,x,FL,330+14*(i%3)),GL if on and q>0 else MUT,(.45+.55*q) if on else .42)
        if on and q>0: f.add(lambda c,x=x: dom(c,x,FL+4,176,470,GL,q,6),16,.35)
    f.add(lambda c:(wj(c,"CO DRUGA OSOBA",W/2,170,130,GL,eo(u,a,a+.3)),wj(c,"W WIEKU 25–34 LATA MIESZKA Z RODZICAMI",W/2,275,66,TXT,eo(u,b,b+.3)),sm(c,"Eurostat, Polska, 2025",W/2,980,40,MUT,eo(u,.6,.9))),24,.4); return fin(f)
def skutki(u,d,C):
    """tabela: kto czuje skutek"""
    f=tlo('w',0); R_=["TELEFON: „MA GRYPĘ”","JEGO POŻYCZKA","BAŁAGAN W NOCY"]; ON=["ŚPI","CZYSTE KONTO","PYTA O ŚNIADANIE"]
    def t(c):
        tx(c,"KTO RANO CZUJE SKUTKI?",W/2,150,100,TXT,eo(u,0,.35)); tx(c,"ON",1060,265,76,AMB,eo(u,.1,.4)); tx(c,"TY",1560,265,76,GL,eo(u,.2,.5))
        for i in range(3):
            a,b,e=C[i*3:i*3+3]; p=eo(u,a,a+.35); y=320+i*205
            box(c,110,y,1700,175,MUT,.10*p,.25*p); tx(c,R_[i],160,y+110,64,TXT,p,-1,mx=620)
            q=eo(u,b,b+.3)
            if q>0: rr(c,1350,y+18,420,139,16); c.set_source_rgba(*RED,.85*q); c.fill(); tx(c,"SKUTEK",1560,y+112,78,INK,q)
            tx(c,ON[i],1060,y+110,60,AMB,eo(u,e,e+.3),mx=440)
    f.add(t,24,.3); return fin(f)
def rodziny(u,d,C):
    f=tlo('w',0); a,b,e=C[:3]
    def t(c):
        n=int(130*ss(u,a-.2,a+1.2)); q=ss(u,b,b+.6); r=ss(u,e,e+.8)
        for i in range(130):
            x=150+(i%26)*64.8; y=430+(i//26)*104; on=i<n; dom(c,x,y,44,58,GL,(.9-.55*q) if on else .1,4)
            if on and q>0: butelka(c,x,y-5,32,RED,q*(1-.55*r),.6,False)
            if on and r>0: k=eo(r,(i%26)/40,(i%26)/40+.35); c.new_path(); c.arc(x+19,y-25,7,0,7); c.set_source_rgba(*GL,k); c.fill(); rr(c,x+11,y-16,16,20,6); c.fill()
        tx(c,f"{max(n,1)} RODZIN",W/2,210,150,GL,eo(u,a-.2,a+.1)); wj(c,"KTOŚ PIJE I NIE CHCE SIĘ LECZYĆ",W/2,320,70,RED,eo(u,b,b+.3)*(1-ss(u,e-.2,e))); wj(c,"PO POMOC PRZYSZLI BLISCY",W/2,320,70,TXT,eo(u,e,e+.3)); sm(c,"Miller, Meyers, Tonigan, USA, 1999",W/2,1000,40,MUT,eo(u,.6,.9))
    f.add(t,24,.35); return fin(f)
def _gr(u,d,A,B,pr=False):
    f=tlo('w',0)
    def t(c):
        for s,(x0,n,ti,w1,w2,col) in enumerate(((190,30,A,"WIELKA ROZMOWA","cała rodzina naraz",MUT),(1060,64,B,"NOWE ZACHOWANIA","spokojnie, na co dzień",TXT))):
            vis=eo(u,.05,.4) if (s==0 or pr) else .0
            if vis<=0: continue
            if s==0 and pr: vis*=.75
            tx(c,w1,x0+335,170,76,col if s else TXT,vis,mx=680); sm(c,w2,x0+335,232,42,MUT,vis)
            for i in range(100):
                X=x0+34+(i%20)*33.4; Y=310+(i//20)*88; on=i<n; q=eo(u,ti+i*.018,ti+.25+i*.018) if on else 0; c.set_source_rgba(*(GL if q>0 else MUT),max(.30*vis,q*vis)); s_=1+.35*sin(min(1,q)*pi); c.new_path(); c.arc(X,Y,9*s_,0,7); c.fill(); rr(c,X-11*s_,Y+13,22*s_,36,9); c.fill()
            if u>ti: tx(c,f"{round(n*ss(u,ti,ti+.018*n+.2))} NA 100",x0+335,905,150 if s else 120,GL if s else TXT,vis)
        sm(c,"tyle osób, które piły, podjęło leczenie",W/2,1010,44,MUT,eo(u,.3,.7))
    f.add(t,24,.4); return fin(f)
def grupa1(u,d,C):
    f_=_gr(u,d,C[0],99); return f_
def grupy(u,d,C): return _gr(u,d,-9,C[0],True)
def licz(u,d,C):
    """25 zl dziennie -> ponad 9 tys -> urlop"""
    f=tlo('w',0); a,b,e=C[:3]; z=ss(u,a+.5,b+.6)
    def t(c):
        tx(c,"25 ZŁ DZIENNIE",W/2,180,120,TXT,eo(u,a,a+.3)*(1-.0)); n=int(365*z)
        for i in range(365):
            x=170+(i%61)*26.3; y=250+(i//61)*36; c.rectangle(x,y,19,26); c.set_source_rgba(*(GL if i<n else MUT),.95 if i<n else .16*eo(u,.1,.5)); c.fill()
        v=int(25*n/25)*25; q=eo(u,a+.6,a+.9); k=1-ss(u,e-.2,e+.1); tx(c,f"{v//1000} {v%1000:03d} ZŁ" if v>=1000 else f"{v} ZŁ",W/2,780,260,GL,q*(.0+k)); sm(c,"w rok",W/2,870,60,MUT,q*k)
        r=eo(u,e,e+.5)
        if r>0:
            c.save(); c.rectangle(0,0,W,838); c.clip(); c.new_path(); c.arc(1380,690,120,0,7); gr=cairo.RadialGradient(1380,690,20,1380,690,120); gr.add_color_stop_rgba(0,1,.85,.4,r); gr.add_color_stop_rgba(1,1,.65,.1,r); c.set_source(gr); c.fill(); 
            for i in range(12): an=i*pi/6+u*.2; P(c,GL,r,8); c.move_to(1380+145*cos(an),690+145*sin(an)); c.line_to(1380+190*cos(an),690+190*sin(an)); c.stroke()
            c.restore(); [(P(c,GL,r*(1-.28*k_),7),[ (c.line_to if X>1120+60*k_ else c.move_to)(X,848+k_*44+9*sin(X/46-u*2+k_)) for X in range(1120+60*k_,1641-60*k_,10)],c.stroke()) for k_ in range(3)]; tx(c,"URLOP.",560,740,200,GL,r); tx(c,"TWÓJ.",560,930,170,TXT,eo(u,e+1.5,e+1.8))
    f.add(t,24,.35); return fin(f)
def automat(u,d,C):
    """automat zjadl 2 zl"""
    f=tlo('w'); a,b,e,g_=C[:4]; kop=sum(max(0,1-abs(u-t_)/.13) for t_ in (e+.55,e+1.15,e+1.75)); X=1180+9*kop*sin(u*70)
    def t(c):
        rr(c,X-210,FL-640,420,640,26); c.set_source_rgba(.08,.07,.055,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(8); c.stroke(); rr(c,X-180,FL-605,270,420,12); c.set_source_rgba(.9,.65,.2,.10); c.fill_preserve(); c.set_source_rgba(*GL,.7); c.set_line_width(5); c.stroke()
        for i in range(3):
            for j in range(3): butelka(c,X-130+j*85,FL-485+i*130,92,GL,.85,.7,False)
        rr(c,X-180,FL-130,270,80,10); c.set_source_rgba(.02,.02,.02,1); c.fill_preserve(); c.set_source_rgba(*GL,.7); c.stroke(); rr(c,X+112,FL-470,72,110,10); c.set_source_rgba(*GL,.14); c.fill(); rr(c,X+140,FL-320,14,60,7); c.set_source_rgba(*GL,1); c.fill()
        z=ss(u,a,a+.6)
        if z<1: moneta(c,lerp(840,X+147,z),lerp(FL-330,FL-290,z)-90*sin(z*pi),30,1,"2")
        q=eo(u,a+.7,a+1.)
        if q>0: box(c,X-20,110,560,130,RED,.9*q,0,24); tx(c,"ZJADŁ 2 ZŁ",X+260,200,84,INK,q,mx=500)
    f.add(t,26,.35); x=780; k=min(1,kop)
    f.people(lambda c: fig(c,x,FL,470,hands=((-1,(x-70,FL-330-60*(u>b and u<e+.3))),(1,(x+95,FL-300-120*(u>b and u<e+.3)*abs(sin(u*9))))),lean=3*k,feet=(-5,4+28*k),knee=1),AMB,1)
    f.add(lambda c:(wj(c,"KRZYCZYSZ",110,230,96,TXT,eo(u,b,b+.3),-1),wj(c,"KOPIESZ",110,345,96,TXT,eo(u,e,e+.3),-1),wj(c,"NIE ODDA",110,500,130,RED,eo(u,g_,g_+.3),-1),sm(c,"i jutro nie będzie pamiętał",112,570,43,MUT,eo(u,g_+1.,g_+1.3),-1)),24,.4); return fin(f)
def grozby(u,d,C):
    """grozby coraz lzejsze"""
    f=tlo('w',0); a,b,e=C[:3]; T=[a,b,b+.9,b+1.7]
    def t(c):
        for i in range(4):
            p=eo(u,T[i],T[i]+.3); sz=150-i*30; y=250+sum((190,160,130,100)[:i]); al=(1,.72,.45,.25)[i]
            if p>0: tx(c,"„JESZCZE RAZ I SIĘ WYPROWADZASZ”",W/2,y,sz*.86,RED,p*al,mx=1650)
        q=eo(u,e,e+.35); tx(c,"TWOJE SŁOWA NIC NIE WAŻĄ",W/2,950,130,TXT,q)
    f.add(t,26,.35); return fin(f)
def uchylone(u,d,C):
    """drzwi otwieraja sie na krotko"""
    f=tlo('c'); a,b,e=C[:3]; p=ss(u,a,a+1.)*(1-ss(u,d-1.5,d-.2)*.82); x,ww=1260,330*p
    def s(c):
        gr=cairo.LinearGradient(x,0,x-900,0); gr.add_color_stop_rgba(0,1,.86,.5,.55*p); gr.add_color_stop_rgba(1,1,.8,.4,0); c.move_to(x,FL); c.line_to(x+ww,FL); c.line_to(x+ww-520,H); c.line_to(x-1000,H); c.close_path(); c.set_source(gr); c.fill(); c.rectangle(x,FL-590,ww,590); c.set_source_rgba(1,.90,.62,1); c.fill(); P(c,GL,1,7); c.rectangle(x,FL-590,330,590); c.stroke()
        if p<1: c.rectangle(x+ww,FL-590,330-ww,590); c.set_source_rgba(.06,.05,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,.9); c.set_line_width(5); c.stroke()
    f.add(s,60,.7*p+.2); f.people(lambda c: R.sit(c,760,FL,430,1,None,.9),AMB,1)
    def t(c):
        z=1-ss(u,e-.25,e)
        for i,(w_,tt) in enumerate((("ZAWALIŁ PRACĘ",a),("JEST MU WSTYD",b))): wj(c,w_,130,250+i*120,96,TXT,eo(u,tt,tt+.3)*z,-1)
        wj(c,"TE DRZWI OTWIERAJĄ SIĘ NA KRÓTKO",W/2,180,104,GL,eo(u,e,e+.3))
    f.add(t,24,.4); return fin(f)
def kapcie(u,d,C):
    """rodzic u sasiadki w kapciach, w domu syn"""
    f=tlo('w'); a,b=C[:2]; 
    f.add(lambda c:(dom(c,560,FL,760,640,GL,.8,7),dom(c,1380,FL,760,640,MUT,.6,7),c.rectangle(1200,FL-330,150,150),c.set_source_rgba(1,.82,.4,.35+.2*(sin(u*9)>.7)),c.fill(),P(c,MUT,.8,5),c.rectangle(1200,FL-330,150,150),c.stroke(),P(c,GL,.9,8),c.move_to(430,FL-116),c.line_to(590,FL-116),c.move_to(440,FL-112),c.line_to(440,FL),c.move_to(580,FL-112),c.line_to(580,FL),c.move_to(438,FL-116),c.line_to(425,FL-280),c.stroke()),22,.35)
    f.people(lambda c: R.sit(c,500,FL,420,1,None,.5),GL,1); f.people(lambda c: fig(c,1500,FL,440,hands=((-1,(1410,FL-250)),(1,None))),AMB,1); k=eo(u,b,b+.3)
    def t(c):
        for i in range(2): rr(c,576+i*40,FL-24,62,24,11); c.set_source_rgba(1,.45,.35,k); c.fill()
        butelka(c,1408,FL-236,120,AMB,1,.5); tx(c,"U SĄSIADKI, W KAPCIACH",560,FL+110,62,GL,k); tx(c,"U CIEBIE",1380,FL+110,62,AMB,k); wj(c,"KTO MA WTEDY WYJŚĆ Z DOMU?",W/2,150,104,TXT,eo(u,a,a+.3))
    f.add(t,22,.35); return fin(f)
def nakaz(u,d,C):
    z=ss(u,C[2]-.5,C[2])
    if 0<z<1: return cv2.addWeighted(_nakaz(u,d,C,0.),1-z,_nakaz(u,d,C,1.),z,0)
    return _nakaz(u,d,C,z)
def _nakaz(u,d,C,z):
    """policja nakazuje opuscic; 14 dni"""
    f=tlo('w'); a,b,e,g_=C[:4]
    if z<1:
        k=1-z; X=560; q=ss(u,b-.2,e-.2); x=lerp(620,1560,q)
        bl=.5+.5*sin(u*8); f.add(lambda c:(c.rectangle(0,0,W/2,H),c.set_source_rgba(.15,.3,1,.07*bl*k),c.fill(),c.rectangle(W/2,0,W/2,H),c.set_source_rgba(1,.15,.1,.06*(1-bl)*k),c.fill(),dom(c,X,FL,760,640,GL,k,8)),0)
        f.people(lambda c: fig(c,380,FL,390),GL,k); idz(f,x,470,u*6,1 if 0<q<1 else 0,AMB,k)
        (u>a-.4) and f.people(lambda c: fig(c,1030,FL,450,hands=((-1,None),(1,(1150,FL-330)))),NIEB,k*eo(u,a-.4,a)); f.add(lambda c:(rr(c,992,FL-476,76,22,8),c.set_source_rgba(*NIEB,k*eo(u,a-.4,a)),c.fill()),12,.4)
    def t(c):
        if z<1: wj(c,"PRAWO JEST PO TWOJEJ STRONIE",W/2,150,100,GL,eo(u,.1,.4)*(1-ss(u,a-.3,a))*(1-z)); wj(c,"POLICJA MOŻE KAZAĆ MU WYJŚĆ",W/2,150,100,TXT,eo(u,a,a+.3)*(1-ss(z,0,.35))); sm(c,"gdy przemoc zagraża Twojemu życiu albo zdrowiu",W/2,970,46,MUT,eo(u,.3,.6)*(1-ss(z,0,.35)))
        if z>0:
            c.rectangle(0,FL-4,W,12); c.set_source_rgba(.043,.043,.043,z); c.fill(); tx(c,"OD RAZU, NA 14 DNI",W/2,220,140,GL,ss(z,.5,1))
            for i in range(14):
                p=eo(u,e+i*.07,e+.25+i*.07); x=255+(i%7)*205; y=330+(i//7)*205; box(c,x,y,180,180,GL,.85*p,0,18); tx(c,str(i+1),x+90,y+125,104,INK,p)
            wj(c,"SĄD MOŻE TO PRZEDŁUŻYĆ",W/2,880,96,TXT,eo(u,g_,g_+.3)); sm(c,"źródło: gov.pl, Ministerstwo Sprawiedliwości",W/2,980,38,MUT,ss(z,.5,1))
    f.add(t,24,.35); return fin(f)
def lubisz(u,d,C):
    """piec kafli: dzialka chor kawa ryby sanatorium"""
    f=tlo('w',0); N_=["DZIAŁKA","CHÓR","KAWA","RYBY","SANATORIUM"]
    def ik(c,i,x,y,p):
        P(c,INK if 0 else GL,p,9)
        if i==0: c.move_to(x,y+70); c.line_to(x,y-20); c.stroke(); [ (c.save(),c.translate(x,y-5),c.rotate(r_),c.scale(1,.5),c.new_path(),c.arc(48,0,44,0,7),c.restore(),c.stroke()) for r_ in (-.7,pi+.7)]; c.new_path(); c.arc(x,y-55,26,0,7); c.stroke()
        if i==1: c.move_to(x-32,y+50); c.line_to(x-32,y-55); c.line_to(x+48,y-72); c.line_to(x+48,y+32); c.stroke(); [ (c.new_path(),c.arc(x+o,y+h_,20,0,7),c.fill()) for o,h_ in ((-50,50),(30,32))]
        if i==2: rr(c,x-58,y-25,96,88,18); c.stroke(); c.new_path(); c.arc(x+42,y+14,24,-1.4,1.4); c.stroke(); [ (c.move_to(x-36+k*26,y-42),c.curve_to(x-52+k*26,y-60,x-20+k*26,y-68,x-36+k*26,y-88+4*sin(u*4+k)),c.stroke()) for k in range(3)]
        if i==3: c.new_path(); c.save(); c.translate(x-8,y); c.scale(1,.52); c.arc(0,0,62,0,7); c.restore(); c.stroke(); c.move_to(x+50,y); c.line_to(x+84,y-32); c.line_to(x+84,y+32); c.close_path(); c.stroke(); c.new_path(); c.arc(x-38,y-8,6,0,7); c.fill()
        if i==4: c.move_to(x-80,y+62); c.line_to(x-15,y-62); c.line_to(x+22,y+5); c.line_to(x+44,y-28); c.line_to(x+88,y+62); c.close_path(); c.stroke()
    def t(c):
        for i in range(5):
            p=eo(u,C[i],C[i]+.35); x=250+i*355; q=.25+.75*p; box(c,x-155,360,310,380,GL if p>0 else MUT,.13*q,(.9 if p>0 else .3)*q,26); 
            if p>0: ik(c,i,x,510,p); tx(c,N_[i],x,690,62,TXT,p,mx=270)
        wj(c,"CZEGO NIE ROBISZ, ODKĄD ON PIJE?",W/2,230,100,GL,eo(u,.05,.35))
    f.add(t,24,.4); return fin(f)
def wesprzyj(u,d,C):
    """przycisk pod filmem"""
    f=tlo('w',0); a,b,e=C[:3]; on=u>a+.9; q=ss(u,a-.4,a)
    def t(c):
        p=eo(u,0,.4); rr(c,120,110,1000,562,26); c.set_source_rgba(.09,.08,.065,p); c.fill_preserve(); c.set_source_rgba(*MUT,.5*p); c.set_line_width(5); c.stroke(); c.new_path(); c.arc(620,391,82,0,7); c.set_source_rgba(*GL,.95*p); c.fill(); c.move_to(595,345); c.line_to(595,437); c.line_to(672,391); c.close_path(); c.set_source_rgba(*INK,p); c.fill()
        c.new_path(); c.arc(180,760,44,0,7); c.set_source_rgba(*GL,p); c.set_line_width(5); c.stroke(); tx(c,"KTO TY JESTEŚ?",250,780,54,TXT,p,-1); k=1+.05*max(0,sin(u*5))*(not on)-.08*max(0,1-abs(u-a-.9)*7)
        if q>0: c.save(); c.translate(925,760); c.scale(k,k); rr(c,-195,-52,390,104,52); c.set_source_rgba(*(GL if on else (.14,.12,.08)),q); c.fill_preserve(); c.set_source_rgba(*GL,q); c.set_line_width(6); c.stroke(); tx(c,"WESPRZYJ",0,24,64,INK if on else GL,q); c.restore()
        z=ss(u,a,a+.8); X,Y=lerp(1250,990,z),lerp(1000,790,z); c.move_to(X,Y); c.line_to(X,Y+78); c.line_to(X+20,Y+60); c.line_to(X+36,Y+92); c.line_to(X+52,Y+84); c.line_to(X+37,Y+53); c.line_to(X+62,Y+50); c.close_path(); c.set_source_rgba(*TXT,eo(u,a-.1,a+.1)); c.fill_preserve(); c.set_source_rgba(*INK,1*eo(u,a-.1,a+.1)); c.set_line_width(4); c.stroke()
        wj(c,"OKOŁO 10 ZŁ",1500,330,130,GL,eo(u,b,b+.3),mx=640); wj(c,"MIESIĘCZNIE",1500,440,84,TXT,eo(u,b+.3,b+.6))
        r=eo(u,e,e+.35)
        if r>0:
            x,y=1470,640; P(c,GL,r,9); rr(c,x-95,y-30,160,150,28); c.stroke(); c.new_path(); c.arc(x+70,y+38,38,-1.4,1.4); c.stroke(); [(c.move_to(x-60+k_*42,y-52),c.curve_to(x-82+k_*42,y-82,x-36+k_*42,y-92,x-60+k_*42,y-124+5*sin(u*4+k_)),c.stroke()) for k_ in range(3)]; tx(c,"JEDNA KAWA",1490,870,76,TXT,r)
    f.add(t,24,.35); return fin(f)
def poradnik(u,d,C):
    """render ksiazki na caly ekran, wolny najazd i przejscie swiatla"""
    global KS
    if KS is None: KS=cv2.imread('ksiazka.png')
    h,w_=KS.shape[:2]; z=(W/w_)*(1.0+.055*ss(u,0,d)); cx,cy=lerp(w_*.52,w_*.47,ss(u,0,d)),lerp(h*.50,h*.525,ss(u,0,d)); ox=min(0,max(W-w_*z,W/2-cx*z)); oy=min(0,max(H-h*z,H/2-cy*z))
    im=cv2.warpAffine(KS,np.float32([[z,0,ox],[0,z,oy]]),(W,H),flags=cv2.INTER_AREA)
    lx=lerp(-500,2500,cl((u-.5)/2.6)); b=np.exp(-(((xx-lx)+.45*(yy-540))/190)**2)[...,None]; im=np.clip(im.astype(np.float32)*(1+.30*b)+b*9,0,255).astype(np.uint8)
    f=Fr(im); a,e=C[0],C[1]
    def t(c):
        gr=cairo.LinearGradient(0,690,0,H); gr.add_color_stop_rgba(0,0,0,0,0); gr.add_color_stop_rgba(1,0,0,0,.72); c.rectangle(0,690,W,390); c.set_source(gr); c.fill()
        wj(c,"PRZEWODNIK DLA RODZIN",1800,930,76,TXT,eo(u,a,a+.35),1,mx=820); wj(c,"LINK W OPISIE",1800,1020,70,GL,eo(u,e,e+.35),1)
    f.add(t,0,0); return f.im
