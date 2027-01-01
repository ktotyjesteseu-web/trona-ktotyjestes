from sc import *
import sc as _s
SS3="Source Sans 3"
GRN=(.55,.80,.50)
def sm(c,s,x,y,sz=44,col=MUT,p=1,al=0,mx=1700): wj(c,s,x,y,sz,col,p,al,fo=SS3,b=True,sp=0,mx=mx)
def C_(C,i): return C[i] if i<len(C) else 99
def spada(u,d,C):
    """najgorsze mija: gora -> zbocze, tygodnie / miesiace"""
    f=tlo('w',0); T=ss(u,.1,d*.8); x0,x1,yb=180,1740,850
    def yv(z): return yb-520*math.exp(-3.1*z)*(1+.10*sin(z*38)*math.exp(-1.2*z))
    def t(c):
        P(c,MUT,.6,4); c.move_to(x0,yb); c.line_to(x1,yb); c.stroke()
        n=int(260*T)
        if n>1:
            c.new_path(); c.move_to(x0,yb)
            for i in range(n): z=i/259; c.line_to(lerp(x0,x1,z),yv(z))
            c.line_to(lerp(x0,x1,(n-1)/259),yb); c.close_path(); g_=cairo.LinearGradient(0,330,0,yb); g_.add_color_stop_rgba(0,1,.36,.22,.55); g_.add_color_stop_rgba(1,.9,.6,.1,.06); c.set_source(g_); c.fill()
            P(c,GL,1,10)
            for i in range(n): z=i/259; (c.line_to if i else c.move_to)(lerp(x0,x1,z),yv(z))
            c.stroke(); z=(n-1)/259; c.arc(lerp(x0,x1,z),yv(z),17,0,7); c.set_source_rgba(*TXT,1); c.fill()
        for i,(w,z) in enumerate((("TYGODNIE",.14),("KILKA MIESIĘCY",.60))): tx(c,w,lerp(x0,x1,z),940,60,TXT,ss(T,z-.05,z+.05))
        wj(c,"NAJGORSZE",1130,300,150,RED,eo(u,C_(C,0),C_(C,0)+.3),mx=1100); wj(c,"MIJA",1130,455,150,GL,eo(u,C_(C,1),C_(C,1)+.3))
    f.add(t,30,.45); return fin(f)
def setka(u,d,C,n=15,m=10,l1="U WIĘKSZOŚCI MIJA SZYBCIEJ",l2="10–15 NA 100: DŁUŻEJ",zr="szacunek prof. Heather Ashton"):
    """100 osob, n podswietlonych (m pewnych, reszta slabiej)"""
    f=tlo('w',0); a=C_(C,0)
    def t(c):
        for i in range(100):
            X=150+(i%20)*52+(0); Y=330+(i//20)*118; q=eo(u,a+i*.06,a+.3+i*.06) if i<n else 0; z=eo(u,.05+(i%20)*.02,.4+(i%20)*.02)
            col=GL if i<m else AMB; s_=(1+.4*sin(min(1,q)*pi))*z; c.set_source_rgba(*(col if q>0 else MUT),max(.38*z,q*(1 if i<m else .7))); c.new_path(); c.arc(X,Y-26,15*s_,0,7); c.fill(); rr(c,X-18*s_,Y-6,36*s_,58,15); c.fill()
        wj(c,l1,150,190,72,TXT,eo(u,.1,.4),-1,mx=1600); big=eo(u,a,a+.35)
        if m!=n: wj(c,"10–15",1510,560,230,GL,big,mx=460); wj(c,"NA 100",1510,690,96,TXT,big)
        else:
            k=round(n*ss(u,a,a+.06*n)); 
            if u>a: tx(c,f"{k}",1510,560,300,GL,1,mx=460); tx(c,"NA 100",1510,690,96,TXT,1)
        sm(c,zr,150,1000,40,MUT,eo(u,.5,.9),-1)
    f.add(t,26,.4); return fin(f)
def siedem(u,d,C): return setka(u,d,C,70,70,"DWA LATA PÓŹNIEJ DALEJ BEZ TABLETEK","","badanie: Vicens i in., Hiszpania, 2016")
def rosnie(u,d,C):
    """dziecko rosnie przy framudze, kreski; ciocia"""
    f=tlo('w'); X=720; T=ss(u,.6,C_(C,0)-.2); h=lerp(210,400,T)
    def r(c):
        P(c,GL,.9,8); c.move_to(X-150,FL); c.line_to(X-150,250); c.stroke(); 
        for i in range(6):
            hh=lerp(210,400,i/5)
            if h>=hh-2: P(c,TXT if i<5 else GL,.95,6); c.move_to(X-170,FL-hh); c.line_to(X-100,FL-hh); c.stroke(); tx(c,("STYCZEŃ","LUTY","MARZEC","KWIECIEŃ","MAJ","CZERWIEC")[i],X-195,FL-hh+12,34,MUT if i<5 else GL,1,1,sp=0)
    f.add(r,26,.5); f.people(lambda c: fig(c,X,FL,h),GL,1)
    q=ss(u,C_(C,0)-.5,C_(C,0)+.4)
    if q>0:
        hx=lerp(2050,1250,q); hh=ss(u,C_(C,1)-.2,C_(C,1)+.2); f.people(lambda c: fig(c,hx,FL,450,hands=((-1,(hx-lerp(60,150,hh),FL-lerp(200,330,hh))),(1,None))),AMB,1)
    f.add(lambda c:(wj(c,"MIESZKASZ Z NIM I NIC NIE WIDZISZ",W/2,150,80,TXT,eo(u,.2,.5)*(1-ss(u,C_(C,0)-.4,C_(C,0)-.1))),wj(c,"„JAKIE ON MA DŁUGIE NOGI!”",W/2,150,92,GL,eo(u,C_(C,1),C_(C,1)+.3))),24,.45); return fin(f)
def tydzien(u,d,C):
    """7 kafli dni: spokoj, spokoj, ... dzien 5 gorzej"""
    f=tlo('w',0); 
    def t(c):
        for i in range(7):
            x=120+i*243; st={0:C_(C,0),1:C_(C,1),4:C_(C,2)}.get(i); p=eo(u,.05+i*.05,.35+i*.05); y=370+(1-p)*40
            on=eo(u,st,st+.3) if st is not None else 0; red=i==4
            jit=sin(u*46)*7*on*max(0,1-(u-(st or 0))/.7) if red else 0
            rr(c,x+jit,y,222,330,22); c.set_source_rgba(*((RED if red else GL) if on>0 else MUT),.10+.80*on if on>0 else .13*p); c.fill()
            col=(.05,.05,.05) if on>.5 else TXT; tx(c,"DZIEŃ",x+111+jit,y+76,44,col,p); tx(c,str(i+1),x+111+jit,y+218,150,col,p)
            if on>0: tx(c,("SPOKÓJ" if not red else "GORZEJ"),x+111+jit,y+292,48,col,on)
        a=C_(C,3); wj(c,"„UDAŁO SIĘ”",W/2,260,110,GL,eo(u,a,a+.3)*(1-ss(u,C_(C,2)-.2,C_(C,2)+.1))); wj(c,"„CO SIĘ ZE MNĄ DZIEJE?”",W/2,260,110,RED,eo(u,C_(C,4),C_(C,4)+.3)); sm(c,"pierwszy tydzień po ostatniej tabletce",W/2,850,50,MUT,eo(u,.3,.6))
    f.add(t,30,.4); return fin(f)
def polowa(u,d,C):
    """slupki 100 -> 50 -> 25 -> 12"""
    f=tlo('w',0); 
    def t(c):
        H0=560; yb=860; vals=[1,.5,.25,.125]; ts=[.1,C_(C,0),C_(C,1),C_(C,1)+.9]
        for i,v in enumerate(vals):
            x=230+i*390; p=eo(u,ts[i],ts[i]+.45)
            if p<=0: continue
            hh=H0*(v if i==0 else lerp(vals[i-1],v,ss(u,ts[i]+.05,ts[i]+.6))); c.rectangle(x,yb-H0*(vals[i-1] if i else 1),270,H0*(vals[i-1] if i else 1)); c.set_source_rgba(*GL,.08*p); c.fill()
            rr(c,x,yb-hh*(p if i==0 else 1),270,hh*(p if i==0 else 1),min(18,hh/2)); c.set_source_rgba(*GL,.95*p); c.fill()
            tx(c,("CAŁY LEK","POŁOWA","POŁOWA Z POŁOWY","I TAK DALEJ")[i],x+135,yb+72,52,TXT,p,mx=350)
        wj(c,"OKRES PÓŁTRWANIA",W-140,250,130,GL,eo(u,.1,.4),1)
    f.add(t,30,.4); return fin(f)
def radio(u,d,C):
    """radio cichnie do zera"""
    f=tlo('w',0); a=C_(C,0); v=1-ss(u,a,d-.3); X,Y=960,600
    def t(c):
        rr(c,X-390,Y-190,780,430,36); c.set_source_rgba(.07,.06,.05,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(8); c.stroke()
        c.arc(X-190,Y+25,140,0,7); c.set_line_width(7); c.stroke()
        for i in range(4): c.arc(X-190,Y+25,28+i*28*(1+.05*v*sin(u*30+i)),0,7); c.set_line_width(4); c.set_source_rgba(*GL,.7); c.stroke()
        rr(c,X+10,Y-130,320,80,12); c.set_source_rgba(*GL,.12); c.fill(); P(c,RED,1,6); c.move_to(X+60,Y-120); c.line_to(X+60,Y-60); c.stroke()
        an=lerp(-2.6,2.0,v)-pi/2+.3; kx,ky=X+170,Y+90; c.arc(kx,ky,82,0,7); c.set_source_rgba(*GL,1); c.fill(); P(c,(.05,.05,.05),1,12); c.move_to(kx+30*cos(an),ky+30*sin(an)); c.line_to(kx+68*cos(an),ky+68*sin(an)); c.stroke()
        P(c,GL,1,7); c.move_to(X+300,Y-190); c.line_to(X+400,Y-400); c.stroke()
        for s in (-1,1):
            for i in range(4):
                r=90+i*75+((u*90)%75); al=v*max(0,1-r/420)
                if al>.02: P(c,TXT,al,9); c.new_path(); (c.arc(X+s*400,Y+20,r,-.6,.6) if s>0 else c.arc(X-400,Y+20,r,pi-.6,pi+.6)); c.stroke()
        for i in range(12): z=i/12; rr(c,X-390+i*66,Y+300,48,30,8); c.set_source_rgba(*(GL if z<v else MUT),1 if z<v else .22); c.fill()
        wj(c,"LEK NIE GAŚNIE.",W/2-20,150,104,TXT,eo(u,.1,.4),1,mx=800); wj(c,"CICHNIE.",W/2+20,150,104,GL,eo(u,a,a+.3),-1)
    f.add(t,30,.45); return fin(f)
def trzy(u,d,C):
    """trzy leki, trzy tempa"""
    f=tlo('w',0); x0,x1,yb,H0=170,1390,880,560
    def t(c):
        P(c,MUT,.7,4); c.move_to(x0,yb-H0-30); c.line_to(x0,yb); c.line_to(x1,yb); c.stroke()
        for i,(n,h,col,s) in enumerate((("XANAX",11,RED,"zwykle pół doby"),("KLONAZEPAM",35,GL,"ponad doba, czasem dwie"),("RELANIUM",72,TXT,"jeszcze wolniej"))):
            a=C_(C,i); T=ss(u,a,a+1.6)
            if T<=0: continue
            P(c,col,1,11); N=120
            for k in range(int(N*T)+1): z=k/N; (c.line_to if k else c.move_to)(lerp(x0,x1,z),yb-H0*.5**(z*96/h))
            c.stroke(); ye=yb-H0*.5**(96/h); q=ss(u,a+.9,a+1.4); X_=1425; Y_=(858,738,600)[i]; tx(c,n,X_,Y_,64,col,q,-1); sm(c,s,X_,Y_+48,38,MUT,q,-1)
        for k in range(1,5): sm(c,f"doba {k}",lerp(x0,x1,k/4),940,36,MUT,eo(u,.1,.4))
        wj(c,"KAŻDY LEK CICHNIE W INNYM TEMPIE",W/2,170,92,TXT,eo(u,.05,.35)); sm(c,"schemat: ile leku zostaje w organizmie po połowie, w przybliżeniu",W/2,1020,34,MUT,eo(u,.4,.7))
    f.add(t,28,.4); return fin(f)
def forum(u,d,C):
    """w internecie pisza ci, ktorym zle; ci ktorym sie udalo wychodza"""
    f=tlo('c',0); a,b=C_(C,0),C_(C,1); W_=["jest mi źle","nie dam rady","boję się","kiedy to minie?","znowu gorzej","nie śpię","jestem sam","czy to normalne?"]
    def t(c):
        for i in range(8):
            q=eo(u,.1+i*.16,.4+i*.16); x=120+(i%2)*430; y=250+(i//2)*165; rr(c,x,y+(1-q)*40,400,130,22); c.set_source_rgba(.17,.09,.08,.95*q); c.fill_preserve(); c.set_source_rgba(*RED,.7*q); c.set_line_width(4); c.stroke(); c.arc(x+58,y+65+(1-q)*40,26,0,7); c.set_source_rgba(*RED,.8*q); c.fill(); tx(c,W_[i],x+105,y+80+(1-q)*40,42,TXT,q,-1,fo=SS3,b=True,sp=0,mx=270)
        wj(c,"PISZĄ CI, KTÓRYM JEST ŹLE",550,170,72,TXT,eo(u,a,a+.3),mx=880); wj(c,"KOMU SIĘ UDAŁO,",1450,170,72,GL,eo(u,b,b+.3),mx=760); wj(c,"JUŻ TAM NIE ZAGLĄDA",1450,260,72,GL,eo(u,b+.6,b+.9),mx=760)
    f.add(t,24,.35); o=_s.FL
    if u>b-.3:
        for i in range(4):
            x=1130+i*170+max(0,u-b)*75; q=ss(u,b-.3+i*.12,b+.1+i*.12)*(1-ss(x,1700,1900)); 
            if q>.02: idz(f,x,330+20*(i%2),u*5+i,col=GL,k=q)
    f.add(lambda c:(c.rectangle(1060,FL,W-1060,3),c.set_source_rgba(*GOLD,.6*ss(u,b-.4,b)),c.fill()),0); return fin(f)
def zegar(u,d,C):
    """3 miesiace pamiec, 6 miesiecy slowa"""
    f=tlo('w',0); a,b=C_(C,0),C_(C,1); X,Y=560,560
    def t(c):
        c.arc(X,Y,330,0,7); c.set_source_rgba(.06,.05,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,.9); c.set_line_width(8); c.stroke()
        z=3*ss(u,a-.3,a+.7)+3*ss(u,b-.3,b+.7); an=-pi/2+z/12*2*pi
        if z>0: c.move_to(X,Y); c.arc(X,Y,300,-pi/2,an); c.close_path(); c.set_source_rgba(*GL,.30); c.fill()
        for i in range(12):
            q=-pi/2+i*pi/6; big=i%3==0; P(c,GL if i<=z+.01 else MUT,1,10 if big else 5); c.move_to(X+(262 if big else 280)*cos(q),Y+(262 if big else 280)*sin(q)); c.line_to(X+306*cos(q),Y+306*sin(q)); c.stroke()
        P(c,TXT,1,12); c.move_to(X,Y); c.line_to(X+235*cos(an),Y+235*sin(an)); c.stroke(); c.arc(X,Y,18,0,7); c.set_source_rgba(*TXT,1); c.fill()
        wj(c,"3 MIESIĄCE",1010,400,130,TXT,eo(u,a,a+.3),-1); wj(c,"PAMIĘĆ",1010,510,90,GL,eo(u,a+.3,a+.6),-1); wj(c,"PÓŁ ROKU",1010,700,130,TXT,eo(u,b,b+.3),-1); wj(c,"SŁOWA",1010,810,90,GL,eo(u,b+.3,b+.6),-1); sm(c,"mój zegar, Twój może chodzić inaczej",1012,930,46,MUT,eo(u,C_(C,2),C_(C,2)+.3),-1)
    f.add(t,30,.45); return fin(f)
def slowo(u,d,C):
    """szuka slowa: litery uciekaja i wracaja puste"""
    f=tlo('c',0); a,b=C_(C,0),C_(C,1); s="SŁOWO"
    def t(c):
        font(c,"Anton",330)
        for i,ch in enumerate(s):
            q=ss(u,a+i*.18,a+.7+i*.18); x=430+i*265; c.set_source_rgba(*GL,(1-q)*eo(u,.05,.35)); c.save(); c.translate(x,640-190*q); c.rotate(.5*q*(1 if i%2 else -1)); w=c.text_extents(ch)[4]; c.move_to(-w/2,0); c.show_text(ch); c.restore(); P(c,TXT,.85,10); c.move_to(x-95,700); c.line_to(x+95,700); c.stroke()
        bl=.5+.5*sin(u*7); tx(c,"?",960,600,300,TXT,ss(u,a+1.4,a+1.8)*(.5+.5*bl)); sm(c,"zwykłe słowo, a w głowie pusto",960,860,56,MUT,eo(u,b,b+.3))
    f.add(t,30,.5); return fin(f)
def noc(u,d,C):
    """19 lat; sen przed i po"""
    f=tlo('c',0); a,b,e=C_(C,0),C_(C,1),C_(C,2)
    def hyp(c,y,al,deep,wk,col,T):
        L=[]; z=0; rnd=random.Random(3)
        import itertools
        seq=[(.05,0),(.09,1),(deep,2),(.07,1),(.05,.5),(.10,1),(deep*.8,2),(.09,1),(wk,0),(.10,1),(deep*.45,2),(.10,.6),(.12,1),(wk,0)]
        s=sum(q for q,_ in seq); P(c,col,al,8); c.move_to(300,y); X=300
        for q,l in seq:
            nx=X+q/s*1320
            if X>300+1320*T: break
            nx=min(nx,300+1320*T); c.line_to(X,y+l*85); c.line_to(nx,y+l*85); X=nx
        c.stroke(); X=300
        for q,l in seq:
            nx=X+q/s*1320
            if l==2 and X<300+1320*T: rr(c,X,y+2*85-14,min(nx,300+1320*T)-X,60,10); c.set_source_rgba(*col,.85*al); c.fill()
            X=nx
    k=1-ss(u,b-.5,b)
    def t(c):
        if k>0:
            n=int(19*ss(u,a,a+1.0)); tx(c,f"{max(n,1)}",W/2-30,700,520,GL,k*eo(u,a-.2,a+.1),1,mx=800); tx(c,"LAT",W/2+30,700,260,TXT,k*eo(u,a+.6,a+.9),-1); sm(c,"tyle średnio brali tabletki na sen",W/2,860,56,MUT,k*eo(u,a,a+.4)); q_=eo(u,.1,.5)*(1-ss(u,a-.4,a-.15)); tx(c,"TABLETKI NA SEN",W/2,600,190,TXT,q_)
        else:
            tx(c,"Z TABLETKĄ",300,215,58,MUT,1,-1); hyp(c,280,.75,.05,.05,MUT,ss(u,b-.2,b+1)); q=eo(u,b+.6,b+.9); tx(c,"PO ODSTAWIENIU",300,610,58,TXT,q,-1); 
            if q>0: hyp(c,680,q,.15,.05,GL,ss(u,b+.6,b+2.2))
            wj(c,"WIĘCEJ SNU GŁĘBOKIEGO",1620,610,72,GL,eo(u,e,e+.3),1,mx=800); sm(c,"schemat jednej nocy; badanie: Morin i in., 2004",W/2,1020,36,MUT,eo(u,b+1,b+1.3))
    f.add(t,28,.4); return fin(f)
def drzwi(u,d,C):
    """troje drzwi: zycie przywala, listek, zamiana; na koncu zamykaja sie"""
    f=tlo('w'); z=C_(C,3); N_=["ŻYCIE PRZYWALA","STARY LISTEK","ZAMIANA"]; 
    for i in range(3):
        a=C_(C,i); o=ss(u,a,a+.6)*(1-ss(u,z+i*.45,z+.35+i*.45)); x=230+i*520; hh=470; ww=300; y=FL-hh
        def r(c,i=i,o=o,x=x,a=a):
            p=eo(u,.05+i*.1,.4+i*.1); c.rectangle(x,y,ww,hh); gr=cairo.LinearGradient(0,y,0,FL); k=.75*o; col=(RED if u<z else GL); gr.add_color_stop_rgba(0,*col,.15*k); gr.add_color_stop_rgba(1,*col,.75*k); c.set_source(gr); c.fill()
            if o>.3:
                q=ss(o,.3,.9); cx=x+ww/2; cy=y+250; P(c,TXT,q,9)
                if i==0: c.move_to(cx-90,cy-90); c.line_to(cx-10,cy-10); c.line_to(cx-40,cy+10); c.line_to(cx+60,cy+110); c.stroke(); c.move_to(cx+60,cy+110); c.line_to(cx+15,cy+105); c.move_to(cx+60,cy+110); c.line_to(cx+55,cy+65); c.stroke()
                if i==1:
                    rr(c,cx-90,cy-60,180,130,16); c.stroke()
                    for kx in range(3):
                        for ky in range(2): c.arc(cx-55+kx*55,cy-28+ky*62,19,0,7); (c.fill() if (kx,ky)!=(0,0) else c.stroke())
                if i==2: c.move_to(cx-60,cy-80); c.line_to(cx-46,cy+90); c.line_to(cx+36,cy+90); c.line_to(cx+50,cy-80); c.close_path(); c.stroke(); c.arc(cx+62,cy,42,-1.3,1.3); c.stroke(); c.set_line_width(26); c.move_to(cx-50,cy-80); c.line_to(cx+42,cy-80); c.stroke()
            P(c,GL,p,8); c.rectangle(x,y,ww,hh); c.stroke(); w2=ww*(1-.86*o); sk=46*o; c.move_to(x,y); c.line_to(x+w2,y-sk*.0+sk*.6); c.line_to(x+w2,FL+sk); c.line_to(x,FL); c.close_path(); c.set_source_rgba(.085,.07,.05,p); c.fill_preserve(); c.set_source_rgba(*GL,p); c.set_line_width(7); c.stroke(); c.arc(x+w2-34*(1-.8*o),y+hh*.54,10,0,7); c.fill()
            tx(c,str(i+1),x+ww/2,y-40,90,GL if o>0 or u>a else MUT,p); wj(c,N_[i],x+ww/2,FL+100,58,TXT,eo(u,a,a+.3),mx=440)
        f.add(r,30,.4)
    f.add(lambda c:(wj(c,"DLACZEGO SIĘ WRACA?",W/2,170,110,TXT,eo(u,.05,.35)*(1-ss(u,z-.4,z-.1))),wj(c,"MOŻESZ JE ZAMKNĄĆ",W/2,170,120,GL,eo(u,z,z+.3))),24,.45); return fin(f)
def lek35(u,d,C):
    f=tlo('w',0); a,b=C_(C,0),C_(C,1)
    def t(c):
        for x,n,ti,w,s,col in ((420,35,a,"DALEJ BRALI","wyraźny lęk",RED),(1140,25,b,"NIE BRALI","wyraźny lęk",GL)):
            p=ss(u,ti,ti+.9); H_=n*13; rr(c,x,850-35*13-20,360,35*13+20,18); c.set_source_rgba(*MUT,.08); c.fill()
            if p>0: rr(c,x,850-H_*p,360,H_*p,18); c.set_source_rgba(*col,.95); c.fill(); tx(c,f"{round(n*p)}",x+180,850-H_*p-30,170,col,1); 
            tx(c,w,x+180,930,64,TXT,eo(u,.1+.2*(x>800),.4+.2*(x>800)))
        wj(c,"WYRAŹNY LĘK U OSÓB NA 100",W/2,150,86,TXT,eo(u,.05,.35)); sm(c,"trzy lata po programie odstawiania; Rickels i in., 1991",W/2,1010,38,MUT,eo(u,.4,.7))
    f.add(t,28,.4); return fin(f)
def wakacje(u,d,C):
    """idzie z walizka ku sloncu nad morzem"""
    f=tlo('w'); X=1420; s=ss(u,0,d)
    def sun(c):
        g_=cairo.RadialGradient(X,FL-60,20,X,FL-60,520); g_.add_color_stop_rgba(0,1,.78,.30,.95); g_.add_color_stop_rgba(.32,1,.62,.12,.55); g_.add_color_stop_rgba(1,1,.5,.05,0); c.rectangle(0,0,W,FL); c.set_source(g_); c.fill(); c.arc(X,FL-60-60*s,150,0,7); c.set_source_rgba(1,.86,.5,1); c.save(); c.clip(); c.rectangle(0,0,W,FL); c.fill(); c.restore()
        for i in range(6): P(c,GL,.55-.07*i,5); y=FL+38+i*32; c.move_to(X-240+i*18+20*sin(u*2+i),y); c.line_to(X+240-i*18+20*sin(u*2+i),y); c.stroke()
    f.add(sun,40,.5); x=lerp(330,860,u/d); h=430; q=h/100
    def wal(c): rr(c,x-150,FL-150,105,135,12); c.set_source_rgba(.07,.06,.05,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(7); c.stroke(); c.move_to(x-112,FL-150); c.line_to(x-75,FL-212); c.line_to(x-13*q,FL-46*q); c.stroke(); c.arc(x-130,FL-9,9,0,7); c.fill(); c.arc(x-65,FL-9,9,0,7); c.fill()
    f.add(wal,20,.4); idz(f,x,h,u*4.4,hands=((-1,(x-13*q,FL-46*q)),(1,(x+13*q-sin(u*4.4)*30,FL-46*q))))
    f.add(lambda c:(wj(c,"BOISZ SIĘ",W/2-20,190,130,TXT,eo(u,C_(C,0),C_(C,0)+.3),1),wj(c,"I JEDZIESZ",W/2+20,190,130,GL,eo(u,C_(C,1),C_(C,1)+.3),-1)),24,.45); return fin(f)
def polowa2(u,d,C):
    f=tlo('w',0); a,b,e=C_(C,0),C_(C,1),C_(C,2)
    def t(c):
        for i,(w,s,ti) in enumerate((("19 LAT","tak długo brali, średnio",a),("60+","tyle mieli lat",b))): x=160+i*430; p=eo(u,ti,ti+.3); rr(c,x,300,390,250,22); c.set_source_rgba(*MUT,.10*p); c.fill(); wj(c,w,x+195,450,120,TXT,p); sm(c,s,x+195,515,38,MUT,p,mx=360)
        q=ss(u,e,e+1.0); X,Y=1400,560; c.new_path(); c.arc(X,Y,300,0,7); c.set_source_rgba(*MUT,.12); c.fill()
        c.new_path(); c.set_line_width(64); c.arc(X,Y,268,-pi/2,-pi/2+2*pi*.62*q); c.set_source_rgba(*GL,1); c.stroke(); wj(c,"PONAD",X,Y-40,90,TXT,eo(u,e,e+.3)); wj(c,"POŁOWA",X,Y+75,120,GL,eo(u,e,e+.3),mx=430); wj(c,"ODSTAWIŁA",160,760,190,GL,eo(u,e+.5,e+.8),-1,mx=820); sm(c,"badanie: Morin i in., 2004",160,1000,38,MUT,eo(u,.4,.7),-1)
    f.add(t,28,.4); return fin(f)
