from sceny import *
def fala(t,u,d):
    f=tlo('c',0); 
    def y(x): return 1120-620*math.exp(-((x-540)/215)**2)+16*sin(x/38+t*4)
    def g(c):
        c.move_to(0,FL+60); [c.line_to(x,y(x)) for x in range(0,W+10,10)]; c.line_to(W,FL+60); c.close_path(); lg=cairo.LinearGradient(0,500,0,FL); lg.add_color_stop_rgba(0,.95,.6,.12,.55); lg.add_color_stop_rgba(1,.2,.1,.02,.1); c.set_source(lg); c.fill(); ram(c,GL,1,8); c.move_to(0,y(0)); [c.line_to(x,y(x)) for x in range(0,W+10,10)]; c.stroke()
        tx(c,"GŁÓD",540,400,130,GL,eo(u,0,.2))
    f.add(g,40,.5); x=lerp(110,980,ss(u,0,d)); sl=(y(x+20)-y(x-20))/40; stoj(f,x,230,TXT,1.,y=y(x)-2,lean=max(-6,min(6,sl*3)),hands=((-1,(x-55,y(x)-150)),(1,(x+55,y(x)-150)))); return f.im
def licz(n,jed,sz=96):
    def s(t,u,d):
        f=tlo('w',0); p=ss(u,.05,min(1.2,d*.7))
        def g(c): ram(c,MUT,.3,22); c.arc(540,740,330,0,7); c.stroke(); ram(c,GL,1,26); c.arc(540,740,330,-pi/2,-pi/2+2*pi*p); c.stroke(); tx(c,str(max(1,round(n*p))),540,850,330,GL); tx(c,jed,540,975,sz,TXT,1,0,480)
        f.add(g,44,.6); return f.im
    return s
def odchodzi(t,u,d):
    f=tlo('w'); a=lerp(1,.45,ss(u,0,d)); but(f,190,620,130,44,900,t,a); idz(f,lerp(430,900,ss(u,0,d)),540,u*7,1,GL,1,2.5); return f.im
def oddech(tw,te):
    def s(t,u,d):
        f=tlo('c',0); t0=t-u
        if t<tw: wd=False; r=lerp(330,170,ss(t,t0,tw))
        elif t<te: wd=True; r=lerp(170,330,ss(t,tw,te))
        else: wd=False; r=lerp(330,150,ss(t,te,t0+d))
        def g(c): c.new_path(); c.arc(540,740,r,0,7); c.set_source_rgba(1,.75,.2,.16); c.fill_preserve(); ram(c,GL,1,10); c.stroke(); ram(c,GL,.3,5); c.arc(540,740,r+45,0,7); c.stroke(); tx(c,"WDECH" if wd else "WYDECH",540,735 if t>=tw else 775,104,TXT); (tx(c,"4" if wd else "6",540,850,104,GL) if t>=tw else None)
        f.add(g,60,.6); return f.im
    return s
def stopb(t,u,d):
    f=tlo('w'); k=min(.9,d*.45); w=1-ss(u,k-.1,k+.1); but(f,850,560,165,56,860,t); idz(f,lerp(150,400,cl(u/k)),520,u*7,w,GL,1,2.5*w); p=eo(u,k,k+.2)
    if p>0:
        def zn(c):
            c.translate(610,560); z=lerp(2.2,1,p); c.scale(z,z); c.new_path(); [c.line_to(165*cos(pi/8+i*pi/4),165*sin(pi/8+i*pi/4)) for i in range(8)]; c.close_path(); c.set_source_rgba(.20,.04,.03,.96*p); c.fill_preserve(); c.set_source_rgba(*RED,p); c.set_line_width(12); c.stroke(); tx(c,"STOP",0,48,128,TXT,p)
        f.add(lambda c:(ram(c,RED,p,9),c.move_to(610,725),c.line_to(610,FL),c.stroke()),20,.5); f.add(zn,40,.6)
    return f.im
def kieliszki(t,u,d):
    f=tlo('w',0); n=1+int(max(0,(u-.9)/.16)); P=[(540,820)] if n<2 else [(200+(i%4)*227,480+(i//4)*290) for i in range(min(n,12))]
    def g(c):
        for i,(x,y) in enumerate(P):
            z=2. if n<2 else .85; c.save(); c.translate(x,y); c.scale(z,z); col=RED if i>3 else GL
            def kl(): c.new_path(); c.move_to(-34,-130); c.curve_to(-34,-20,-16,20,0,24); c.curve_to(16,20,34,-20,34,-130)
            c.save(); kl(); c.close_path(); c.clip(); c.rectangle(-40,-95,80,130); c.set_source_rgba(1,.80,.35,.85); c.fill(); [ (c.new_path(),c.arc(-14+((j*17)%30),20-((u*60+j*31)%110),3,0,7),c.set_source_rgba(1,1,1,.8),c.fill()) for j in range(6)]; c.restore()
            ram(c,col,1,5); kl(); c.move_to(0,24); c.line_to(0,105); c.move_to(-30,107); c.line_to(30,107); c.stroke(); c.restore()
        if n>1: tx(c,str(min(n,12))+("…" if n>11 else ""),540,1240,130,RED if n>3 else GL)
    f.add(g,30,.5); return f.im
def domino2(a_,b_):
    def s(t,u,d):
        f=tlo('w'); n=9
        def g(c):
            for i in range(n):
                a=ss(u,.35+i*.16,.75+i*.16)*1.12; h=200+i*52; x=80+i*90; w=26
                if i==n-1: a=min(a,.25)
                c.save(); c.translate(x+w,FL); c.rotate(a); c.rectangle(-w,-h*.86,w,h*.86); c.set_source_rgba(.05,.05,.05,.9); c.fill_preserve(); c.set_source_rgba(*(RED if a>.1 else GL),1); c.set_line_width(5); c.stroke(); c.restore()
            tx(c,a_,70,430,84,GL,eo(u,0,.3),-1); tx(c,b_,1010,560,84,RED,eo(u,1.4,1.7),1)
        f.add(g,26,.5); return f.im
    return s
def wolnosc(t,u,d):
    f=Fr(cv2.addWeighted(cv2.add(BASE,COLD),.0,cv2.add(cv2.add(BASE,WARM),R.SUN),1,0)); up=ss(u,.2,1.)
    def g(c):
        c.save(); c.rectangle(0,0,W,FL); c.clip(); c.new_path(); c.arc(540,860,230,0,7); c.set_source_rgba(1,.80,.32,.9); c.fill(); ram(c,(1,.8,.32),.7,8)
        for i in range(16): a=i*pi/8+t*.12; r=330+22*sin(t*3+i); c.move_to(540+270*cos(a),860+270*sin(a)); c.line_to(540+r*cos(a),860+r*sin(a)); c.stroke()
        c.restore(); c.rectangle(0,FL,W,3); c.set_source_rgba(*GOLD,.7); c.fill()
    f.add(g,80,.7); stoj(f,540,640,GL,1.,hands=((-1,(540-lerp(85,230,up),FL-lerp(300,560,up))),(1,(540+lerp(85,230,up),FL-lerp(300,560,up))))); f.add(lambda c: tx(c,"2027",540,380,190,TXT,eo(u,.3,.6)),30,.5); return f.im
def maska(t,u,d):
    f=tlo('c'); stoj(f,540,820,MUT,.8,lean=.5*sin(t*2)); p=ss(u,.7,1.3); x=540+230*p; y=478+60*p
    def g(c):
        c.save(); c.translate(x,y); c.rotate(.5*p); c.scale(1.25,1.25); c.new_path(); c.arc(0,0,72,0,7); c.set_source_rgba(.12,.09,.02,1); c.fill_preserve(); ram(c,GL,1,6); c.arc(0,0,72,0,7); c.stroke(); c.arc(-26,-16,7,0,7); c.fill(); c.new_path(); c.arc(26,-16,7,0,7); c.fill(); ram(c,GL,1,7); c.arc(0,4,38,.25,pi-.25); c.stroke(); c.restore()
        if p>.5: ram(c,(.6,.75,1.),p,5); [ (c.new_path(),c.arc(540+s_*22,492+((u*90+s_*30)%70),6,0,7),c.fill()) for s_ in (-1,1)]
    f.add(g,30,.5); return f.im
def serce(t,u,d):
    f=tlo('w',0); z=3.4*(1+.08*max(0,sin(t*5)))
    def g(c): c.translate(540,740); c.scale(z,z); c.new_path(); c.move_to(0,72); c.curve_to(-130,-10,-70,-105,0,-42); c.curve_to(70,-105,130,-10,0,72); c.close_path(); c.set_source_rgba(.55,.33,.04,.75); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(4); c.stroke()
    f.add(g,60,.7); return f.im
def krata(t,u,d):
    f=tlo('w'); p=ss(u,.35,1.1); f.im=cv2.add(f.im,cv2.convertScaleAbs(R.radial(540,900,650,(.75,.52,.12)),alpha=.7*p)); stoj(f,540,600,GL,1.)
    def g(c):
        ram(c,(.75,.77,.82),.95,12)
        for i in range(7): x0=180+i*120; x=x0+(-1 if x0<540 else 1)*p*(380 if x0!=540 else 420); c.move_to(x,380); c.line_to(x,FL); c.stroke()
    f.add(g,20,.4); return f.im
def odzysk(t,u,d):
    f=tlo('c'); p=ss(u,.1,d*.9); h=820; m=f.people(lambda c: fig(c,540,FL,h),MUT,.8); y=int(lerp(FL,FL-h-20,p)); g=np.zeros((H,W,3),np.uint8); g[y:FL]=(18,120,215)
    f.im=cv2.add(f.im,cv2.multiply(g,cv2.merge([m]*3),scale=1/255)); f.im=cv2.add(f.im,cv2.convertScaleAbs(R.blur(cv2.multiply(g,cv2.merge([m]*3),scale=1/255),70),alpha=.7)); return f.im
def uwaga(L):
    def s(t,u,d):
        f=tlo('r',0); z=1+.03*sin(t*7)
        def g(c):
            c.save(); c.translate(540,640); c.scale(z,z); c.new_path(); c.move_to(0,-250); c.line_to(280,220); c.line_to(-280,220); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.2,.04,.03,.9); c.fill_preserve(); c.set_source_rgba(*RED,1); c.set_line_width(18); c.stroke(); tx(c,"!",0,165,300,TXT); c.restore()
            for i,(w,a) in enumerate(L): tx(c,w,540,1040+i*125,112,TXT if i else RED,eo(t,a,a+.2))
        f.add(g,44,.5); return f.im
    return s
def krzyz(c,x,y,r,col=GL,a=1.): ram(c,col,a,6); w=r*.36; c.new_path(); [c.line_to(x+p*1.,y+q) for p,q in ((-w,-r),(w,-r),(w,-w),(r,-w),(r,w),(w,w),(w,r),(-w,r),(-w,w),(-r,w),(-r,-w),(-w,-w))]; c.close_path(); c.stroke()
def lekarz(t,u,d):
    f=tlo('w'); f.people(lambda c: sit(c,330,FL,560,1,(430,FL-190),head=lerp(.6,.15,ss(u,.3,1.2))),GL,1.); x=lerp(1000,700,ss(u,0,.8)); stoj(f,x,640,TXT,.9,hands=((-1,(lerp(x-85,470,ss(u,.8,1.3)),FL-lerp(300,410,ss(u,.8,1.3)))),(1,None)))
    f.add(lambda c:(krzyz(c,x,FL-430,34,RED),krzyz(c,540,430,95,RED,eo(u,.1,.4))),30,.7); return f.im
def tel112(t,u,d):
    f=tlo('r',0); z=sin(t*28)*.05*(sin(t*4)>0)
    def g(c):
        c.save(); c.translate(540,680); c.rotate(z); rr(c,-190,-340,380,680,50); c.set_source_rgba(.05,.05,.05,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(10); c.stroke(); tx(c,"112",0,60,220,TXT); c.new_path(); c.arc(0,225,52,0,7); c.set_source_rgba(.25,.75,.35,1); c.fill(); c.restore()
        ram(c,RED,.4+.4*sin(t*8),8); [(c.new_path(),c.arc(540,680,430+k*50,s_-.35,s_+.35),c.stroke()) for k in (0,1) for s_ in (0,pi)]
    f.add(g,40,.6); return f.im
def puls(t,u,d):
    f=tlo('r',0); x1=lerp(60,1020,cl(u/max(d*.75,.1)))
    def y(x): q=(x%300)/300; return 740-(260*math.exp(-((q-.45)/.03)**2)-140*math.exp(-((q-.53)/.03)**2))
    def g(c): ram(c,RED,1,11); c.move_to(60,740); [c.line_to(x,y(x)) for x in range(60,int(x1)+1,4)]; c.stroke(); c.new_path(); c.arc(x1,y(x1),16,0,7); c.set_source_rgba(*TXT,1); c.fill()
    f.add(g,40,.7); return f.im
def dwa(a_,b_):
    def s(t,u,d):
        f=tlo('w',0); p=ss(u,.5,1.2)
        def g(c):
            for i,(w,s_,col) in enumerate(((a_,-1,GL),(b_,1,TXT))):
                x=540; y=740+s_*lerp(60,230,p); rr(c,150,y-120,780,240,40); c.set_source_rgba(.06,.06,.06,.97); c.fill_preserve(); c.set_source_rgba(*col,1); c.set_line_width(8); c.stroke(); tx(c,w,x,y+58,160,col)
            tx(c,"≠",540,790,150,RED,ss(u,1.,1.3)) if 0 else (ram(c,RED,ss(u,1.,1.3),14),c.move_to(470,722),c.line_to(610,722),c.move_to(470,758),c.line_to(610,758),c.move_to(575,690),c.line_to(505,790),c.stroke())
        f.add(g,34,.5); return f.im
    return s
def odtrucie(t,u,d):
    f=tlo('w'); h=800; q=1-ss(u,.2,d); r=random.Random(5); m=f.people(lambda c: fig(c,540,FL,h),GL,1.)
    def g(c):
        for i in range(46):
            x=540+r.uniform(-75,75); y=FL-r.uniform(330,650); v=r.uniform(.3,1.); a=r.uniform(-pi,pi); e=ss(u,v*d*.7,v*d*.7+.9); R_=e*420; c.new_path(); c.arc(x+R_*cos(a),y+R_*sin(a)*.8,r.uniform(6,13),0,7); c.set_source_rgba(*RED,(1-e)*.95); c.fill()
    f.add(g,26,.6); return f.im
def rozmowa(t,u,d):
    f=tlo('w'); f.people(lambda c: sit(c,250,FL,600,1,(370,FL-200),head=.1+.04*sin(t*3)),GL,1.); f.people(lambda c: sit(c,830,FL,600,-1,(710,FL-200),head=.1+.04*sin(t*3+2)),GL,.85)
    def g(c):
        for i,(x,y,k) in enumerate(((400,560,1),(690,430,-1))):
            p=eo(u,.1+i*.6,.4+i*.6); 
            if p<=0: continue
            rr(c,x-140*p,y-80*p,280*p,160*p,40*p+1); c.set_source_rgba(.06,.06,.06,.95); c.fill_preserve(); c.set_source_rgba(*GL,p); c.set_line_width(6); c.stroke()
            for j in range(3): c.new_path(); c.arc(x+(j-1)*55,y+8*sin(t*6+j),12,0,7); c.set_source_rgba(*TXT,p); c.fill()
    f.add(g,26,.5); return f.im
def schody(t,u,d):
    f=tlo('w'); p=ss(u,.3,1.2)
    def g(c):
        ram(c,GL,1,7); c.move_to(330,FL)
        for i in range(5): c.line_to(330+i*150,FL-(i+1)*130); c.line_to(480+i*150,FL-(i+1)*130)
        c.stroke(); tx(c,"1. KROK",330,520,130,GL,eo(u,.9,1.2),0,560); c.rectangle(334,FL-126,146,126); c.set_source_rgba(*GL,.35*p); c.fill()
    f.add(g,30,.5); x=lerp(190,405,p); y=lerp(FL,FL-130,p); stoj(f,x,430,GL,1.,y=y-30*sin(p*pi),lean=2*sin(p*pi),feet=(-4-8*sin(p*pi),4+8*sin(p*pi))); return f.im
def bateria(t,u,d):
    f=tlo('c'); dn=ss(u,.2,1.2); f.people(lambda c: sit(c,400,FL,700,1,(600,lerp(985,996,dn)),head=lerp(.35,1.0,dn)),GL,.95); stol(f,530,440,1010)
    def g(c): lv=lerp(.5,.10,ss(u,0,1.)); col=GL if lv>.2 else RED; c.set_line_width(9); c.rectangle(610,430,310,150); c.set_source_rgba(*col,1); c.stroke(); c.rectangle(928,478,20,54); c.fill(); c.rectangle(626,446,278*lv,118); c.set_source_rgba(*col,1 if lv>.2 else .5+.5*sin(t*16)); c.fill()
    f.add(g,34,.6); return f.im
def drzenie(t,u,d):
    f=tlo('c'); j=random.Random(int(t*30)); a=lambda: j.uniform(-6,6); x=430+a()*.5; q=7.6; stoj(f,x,760,GL,1.,hands=((-1,(x-105+a(),FL-420+a())),(1,(x+105+a(),FL-420+a()))))
    def g(c):
        for i in range(7): p=(u*.9+i*.37)%1; c.new_path(); X=x-95+((i*53)%200); Y=lerp(520,760,p); c.arc(X,Y,8,0,7); c.set_source_rgba(.55,.8,1.,sin(p*pi)); c.fill()
        tx(c,"DRGAWKI?",800,560,96,TXT,eo(u,.5,.8),0,420); tx(c,"DZWOŃ",800,690,96,TXT,eo(u,.7,1.),0,420); tx(c,"112",800,900,210,RED,eo(u,.8,1.1),0,420)
    f.add(g,24,.5); return f.im
def kubek(nap,zle):
    def s(t,u,d):
        f=tlo('w',0)
        def g(c):
            ram(c,GL,1,9); c.move_to(320,640); c.line_to(350,960); c.curve_to(360,1010,680,1010,690,960); c.line_to(720,640); c.close_path(); c.stroke(); c.arc(735,790,85,-pi/2,pi/2); c.stroke()
            for i in range(3): X=430+i*90; ram(c,MUT,.8,7); c.move_to(X,590); [c.line_to(X+18*sin(k/9+t*4+i),590-k*4) for k in range(40)]; c.stroke()
            if zle: q=eo(u,.4,.7); ram(c,RED,q,26); c.move_to(230,1030); c.line_to(230+620*q,1030-520*q); c.stroke()
            else: c.save(); c.translate(520,820); c.rotate(.4); ram(c,(.45,.85,.4),1,7); c.move_to(0,110); c.curve_to(-110,30,-80,-80,0,-130); c.curve_to(80,-80,110,30,0,110); c.line_to(0,-90); c.stroke(); c.restore()
            tx(c,nap,540,1190,130,RED if zle else GL)
        f.add(g,30,.5); return f.im
    return s
def sen(zly):
    def s(t,u,d):
        f=tlo('c'); a=sin(t*3.2)*.05 if zly else 0
        def g(c):
            c.new_path(); c.arc(820,450,105,0,7); c.set_source_rgba(1,.86,.5,.95); c.fill(); c.new_path(); c.arc(868,415,95,0,7); c.set_source_rgba(.045,.05,.06,1); c.fill()
            for i in range(9): c.new_path(); c.arc(90+(i*211)%640,300+(i*97)%290,4+2*sin(t*3+i),0,7); c.set_source_rgba(1,.9,.6,.8); c.fill()
            if zly: tx(c,"3:00",330,640,130,RED,.5+.5*sin(t*6))
            else: [tx(c,"Z",450+i*85+20*p,840-i*70-40*p,80+i*24,TXT,sin(p*pi)) for i in range(3) for p in ((u*.5+i*.33)%1,)]
        f.add(g,40,.5)
        def lez(c): c.save(); c.translate(230,1010); c.rotate(pi/2+a); fig(c,0,0,620,hands=((-1,(-30,-300)),(1,(30,-300)))) ; c.new_sub_path(); c.restore()
        def lez2(c): c.save(); c.translate(880,1010); c.rotate(-pi/2+a); fig(c,0,0,620); c.new_sub_path(); c.restore()
        f.people(lez2,GL,1.)
        def l(c): ram(c,GOLD,1,8); c.move_to(120,900); c.line_to(120,FL); c.move_to(960,1010); c.line_to(960,FL); c.stroke(); c.rectangle(120,1085,840,60); c.set_source_rgba(.07,.06,.04,1); c.fill_preserve(); c.set_source_rgba(*GOLD,1); c.stroke()
        f.over(l); return f.im
    return s
def wykres(t,u,d):
    f=tlo('w',0); p=ss(u,.1,1.6)
    def g(c):
        ram(c,MUT,.6,5); c.move_to(170,420); c.line_to(170,1080); c.line_to(960,1080); c.stroke()
        for fn,col in ((lambda x: 560-60*sin(x*9),GL),(lambda x: 720+290*x+30*sin(x*16),RED)):
            ram(c,col,1,12); [c.line_to(190+740*x/60*1.,fn(x/60)) for x in range(int(60*p)+1)]; c.stroke()
        tx(c,"BEZ ALKOHOLU",200,440,78,GL,eo(u,.2,.5),-1); tx(c,"PO ALKOHOLU",940,840,78,RED,eo(u,.6,.9),1); tx(c,"JAKOŚĆ SNU",565,1180,80,TXT)
    f.add(g,30,.5); return f.im
def fazy(t,u,d):
    f=tlo('c',0); p=ss(u,.1,1.4)
    def g(c):
        Y=(560,700,840,980); K_=(0,1,2,3,2,1,0,1,2,3,1,0); ram(c,GL,1,11); n=int(len(K_)*p)+1
        for i in range(min(n,len(K_))): X=130+i*70; z=random.Random(int(t*12)+i).uniform(-26,26) if u>1.5 and i>3 else 0; y=min(Y[K_[i]],Y[1]+40 if u>1.5 and i>3 else 9999)+z; c.line_to(X,y); c.line_to(X+70,y)
        c.stroke(); tx(c,"FAZY SNU",540,430,130,TXT); c.set_dash([14,14]); ram(c,MUT,.6,4); c.move_to(110,980); c.line_to(980,980); c.stroke(); c.set_dash([]); tx(c,"GŁĘBOKI SEN",540,1090,92,RED if u>1.5 else GL)
    f.add(g,34,.5); return f.im
def slupki(t,u,d):
    f=tlo('w')
    def g(c):
        for i in range(6): p=eo(u,.1+i*.16,.5+i*.16); h=(130+i*115)*p; rr(c,110+i*148,FL-h-2,112,h+2,10); lg=cairo.LinearGradient(0,FL-h,0,FL); lg.add_color_stop_rgba(0,1,.78,.16,.95); lg.add_color_stop_rgba(1,.5,.33,.02,.5); c.set_source(lg); c.fill()
        q=ss(u,.6,1.4); ram(c,TXT,q,10); c.move_to(130,900); c.curve_to(400,860,600,700,130+720*q,900-480*q); c.stroke(); c.save(); c.translate(130+720*q,900-480*q); c.rotate(-.7); c.move_to(-46,-30); c.line_to(0,0); c.line_to(-46,30); c.stroke(); c.restore()
    f.add(g,34,.5); return f.im
def mgla(czysci):
    def s(t,u,d):
        f=tlo('w',0); q=1-ss(u,.2,d*.85) if czysci else .55+.45*ss(u,0,1)
        def g(c):
            c.new_path(); c.arc(610,640,130,0,7); c.set_source_rgba(1,.8,.3,.9*(1-.8*q)); c.fill(); ram(c,TXT,.95,8); c.move_to(420,1235); c.curve_to(420,1130,430,1090,380,1040); c.curve_to(210,900,200,420,560,360); c.curve_to(860,330,920,560,890,700); c.line_to(960,850); c.curve_to(965,880,940,890,890,890); c.curve_to(890,1010,880,1060,760,1050); c.line_to(735,1235); c.stroke()
        f.add(g,50,.7); m=np.zeros((H//8,W//8),np.uint8); r=random.Random(2)
        for i in range(26): x=(r.uniform(0,1100)+t*r.uniform(15,45))%1200-60; cv2.circle(m,(int(x/8),int((r.uniform(400,1000))/8)),int(r.uniform(9,20)),int(150*q),-1)
        m=cv2.resize(cv2.GaussianBlur(m,(41,41),0),(W,H)); M=cv2.merge([m]*3); f.im=cv2.add(cv2.multiply(f.im,255-M,scale=1/255),cv2.convertScaleAbs(M,alpha=.62)); return f.im
    return s
def lista(L,x_=False):
    def s(t,u,d):
        f=tlo('w',0)
        def g(c):
            for i,(w,a) in enumerate(L):
                p=eo(t,a,a+.2); y=560+i*230; rr(c,110,y-105,860,175,30); c.set_source_rgba(.07,.07,.07,.95*p); c.fill_preserve(); c.set_source_rgba(*(RED if x_ else GL),p); c.set_line_width(6); c.stroke(); tx(c,w,540,y+28,120,TXT,p,0,780)
        f.add(g,28,.45); return f.im
    return s
