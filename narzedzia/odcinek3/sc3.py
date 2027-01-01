from sc2 import *
import sc2 as _s2
INK=(.06,.05,.045); DNI=["PONIEDZIAŁEK","WTOREK","ŚRODA","CZWARTEK","PIĄTEK","SOBOTA","NIEDZIELA"]
def box(c,x,y,w,h,col,a=.12,obr=0,r=20):
    if a<=0 and obr<=0: return
    rr(c,x,y,w,h,r); c.set_source_rgba(*col,a); c.fill_preserve() if obr else c.fill()
    if obr: c.set_source_rgba(*col,obr); c.set_line_width(6); c.stroke()
def iks(c,x,y,s,p,col=RED,lw=12,a=1):
    if p<=0: return
    P(c,col,a,lw); q=min(1,p*2); c.move_to(x-s,y-s); c.line_to(x-s+2*s*q,y-s+2*s*q); c.stroke()
    if p>.5: q=p*2-1; P(c,col,a,lw); c.move_to(x+s,y-s); c.line_to(x+s-2*s*q,y-s+2*s*q); c.stroke()
def butelka(c,x,y,h,col=GL,a=1.,pel=.7,fill=True):
    """y = spod"""
    w=h*.30; n=w*.34; c.new_path(); c.move_to(x-w/2,y); c.line_to(x-w/2,y-h*.55); c.curve_to(x-w/2,y-h*.68,x-n/2,y-h*.68,x-n/2,y-h*.78); c.line_to(x-n/2,y-h); c.line_to(x+n/2,y-h); c.line_to(x+n/2,y-h*.78); c.curve_to(x+n/2,y-h*.68,x+w/2,y-h*.68,x+w/2,y-h*.55); c.line_to(x+w/2,y); c.close_path()
    if fill: c.set_source_rgba(*INK,a); c.fill_preserve()
    c.save(); c.clip_preserve(); pth=c.copy_path(); c.new_path(); c.rectangle(x-w,y-h*.62*pel,2*w,h); c.set_source_rgba(*col,.35*a); c.fill(); c.restore(); c.new_path(); c.append_path(pth); c.set_source_rgba(*col,a); c.set_line_width(7); c.stroke()
def kufel(c,x,y,h,u,a=1.,pel=.8):
    w=h*.62; rr(c,x-w/2,y-h,w,h,22); c.set_source_rgba(*INK,a); c.fill_preserve(); c.save(); c.clip(); gr=cairo.LinearGradient(0,y-h*pel,0,y); gr.add_color_stop_rgba(0,1,.74,.18,.95*a); gr.add_color_stop_rgba(1,.75,.42,.04,.95*a); c.rectangle(x-w,y-h*pel,2*w,h); c.set_source(gr); c.fill()
    for i in range(16): z=((i*.37+u*(.10+.03*(i%4)))%1); c.new_path(); c.arc(x-w*.40+((i*97)%100)/100*w*.8,y-z*h*pel,4+i%4,0,7); c.set_source_rgba(1,.93,.7,.6*a*(1-z*.5)); c.fill()
    c.restore()
    for i in range(7): c.new_path(); c.arc(x-w/2+w*(i+.5)/7,y-h*pel-4+6*sin(i*2.1),w*.105,0,7); c.set_source_rgba(.97,.94,.86,a); c.fill()
    rr(c,x-w/2,y-h,w,h,22); c.set_source_rgba(*GL,a); c.set_line_width(9); c.stroke(); P(c,GL,a,24); c.new_sub_path(); c.arc(x+w/2+4,y-h*.48,h*.22,-1.35,1.35); c.stroke()
    for i,(dx,sp) in enumerate(((-.28,.10),(.05,.07),(.3,.13))): z=(u*sp+i*.3)%1; c.new_path(); c.arc(x+dx*w,y-h*.9+z*h*.82,8,0,7); c.set_source_rgba(.95,.97,1,.9*a); c.fill()
def papier(u,d,C):
    """30 dni -> zaswiadczenie z pieczatka -> 11 miesiecy"""
    f=tlo('w',0); a,b,e=C[0]+.9,C[1],C[2]; p=eo(u,.05,.5); z=ss(u,b,b+.8)
    def t(c):
        X,Y=lerp(960,520,z),560; s=lerp(1,.86,z); c.save(); c.translate(X,Y); c.rotate(-.035*p); c.scale(s*(.9+.1*p),s*(.9+.1*p)); rr(c,-430,-330,860,660,14); c.set_source_rgba(.95,.92,.84,p); c.fill(); rr(c,-400,-300,800,600,8); c.set_source_rgba(.35,.27,.12,.8*p); c.set_line_width(4); c.stroke()
        tx(c,"ZAŚWIADCZENIE",0,-190,92,(.12,.10,.08),p); tx(c,"Przez 30 dni nie piłem.",0,-70,58,(.2,.17,.14),p,fo=SS3,b=True,sp=0); tx(c,"Nie mam problemu.",0,10,58,(.2,.17,.14),p,fo=SS3,b=True,sp=0)
        for k in range(2): c.rectangle(-300,90+k*60,280 if k else 360,7); c.set_source_rgba(.35,.3,.25,.35*p); c.fill()
        q=ss(u,a,a+.18)
        if q>0:
            k=1+.8*(1-q); c.save(); c.translate(215,165); c.rotate(-.28); c.scale(k,k); c.new_path(); c.arc(0,0,118,0,7); c.set_source_rgba(.75,.13,.08,.9*q); c.set_line_width(10); c.stroke(); c.arc(0,0,98,0,7); c.set_line_width(4); c.stroke(); tx(c,"WAŻNE",0,2,62,(.75,.13,.08),.9*q); tx(c,"11 MIESIĘCY",0,48,32,(.75,.13,.08),.9*q); c.restore()
        c.restore()
        if z>0:
            for i in range(12):
                q=eo(u,e+i*.07,e+.25+i*.07); x=1060+(i%4)*195; y=330+(i//4)*180; 
                box(c,x,y,170,150,GL if i==0 else MUT,(.9 if i==0 else .16)*max(q,.35*z),0,14); tx(c,["STY","LUT","MAR","KWI","MAJ","CZE","LIP","SIE","WRZ","PAŹ","LIS","GRU"][i],x+85,y+62,44,INK if i==0 else TXT,max(q,.5*z))
                if i==0: P(c,INK,z,11); c.move_to(x+55,y+105); c.line_to(x+78,y+126); c.line_to(x+120,y+84); c.stroke()
                elif q>0: butelka(c,x+85,y+140,66,RED,q)
    f.add(t,24,.25); return fin(f)
def poniedz(u,d,C):
    """tydzien: karty spadaja na poniedzialek, kolumna ugina sie"""
    f=tlo('w',0); K=[("WSZYSTKO",.25),("DIETA",C[1]),("SIŁOWNIA",C[2]-.6),("NIEPICIE",C[3])]; e=C[4]
    def t(c):
        for i in range(7):
            p=eo(u,.05+i*.04,.35+i*.04); x=110+i*245; on=i==0; box(c,x,300,226,590,GL if on else MUT,(.13 if on else .07)*p,(.9 if on else 0)*p,18); tx(c,DNI[i],x+113,362,40,GL if on else MUT,p,mx=200)
            if i and u>e+.6: q=eo(u,e+.6+i*.05,e+1+i*.05); tx(c,"pusto",x+113,600,40,MUT,.6*q,fo=SS3,b=True,sp=0)
        n=0; st=[]
        for s,a in K:
            q=cl((u-a)/.45)
            if q>0: st.append((s,q))
        ex=[("BIEGANIE",e+.0),("ANGIELSKI",e+.35),("PORZĄDKI",e+.7),("SEN O 22",e+1.05)]
        for s,a in ex:
            q=cl((u-a)/.4)
            if q>0: st.append((s,q))
        h=62
        for i,(s,q) in enumerate(st):
            y=870-(i+1)*(h-2); y=lerp(-90,y,q*q) if q<1 else y; o=6*sin(i*2.3); rr(c,120+o,y,206,h-8,10); c.set_source_rgba(*(RED if s=="NIEPICIE" else GL),1); c.fill(); tx(c,s,223+o,y+41,34,INK,1,mx=190)
        wj(c,"OD PONIEDZIAŁKU",W/2,190,130,GL,eo(u,C[0]+.4,C[0]+.7)*(1-ss(u,e-.2,e+.1))); wj(c,"NAJBARDZIEJ ZAPRACOWANY DZIEŃ",W/2,190,104,TXT,eo(u,e+.5,e+.9))
    f.add(t,24,.3); return fin(f)
def odkiedy(u,d,C):
    """poniedzialek -> pierwszy -> nowy rok; przeskoki; w sylwestra oproznia polke"""
    f=tlo('w',0); T=[.05,C[0],C[1]]; e=C[2]; N_=[("OD","PONIEDZIAŁKU"),("OD","PIERWSZEGO"),("OD NOWEGO","ROKU")]; k=1-ss(u,e-.1,e+.3)
    def t(c):
        for i in range(3):
            p=eo(u,T[i],T[i]+.35)*k; x=330+i*630; 
            if p<=0: continue
            box(c,x-250,420,500,330,GL if i==2 else MUT,.14*p,.9*p if i==2 else .4*p); tx(c,N_[i][0],x,530,70,TXT,p); tx(c,N_[i][1],x,665,110,GL,p,mx=440)
            if i<2: iks(c,x,585,120,cl((u-T[i+1]+.5)/.4)*(k>0),RED,18,k)
            if i:
                q=ss(u,T[i]-.35,T[i]+.1); P(c,GL,k*.9,8); x0=x-630; c.new_path(); n=int(40*q)
                for j in range(n+1): z=j/40; (c.line_to if j else c.move_to)(lerp(x0,x,z),390-200*sin(z*pi))
                c.stroke()
        q=eo(u,e,e+.4)
        if q>0:
            tx(c,"SYLWESTER: „ŻEBY NIE KUSIŁO”",W/2,200,104,TXT,q); P(c,GL,q,8); c.move_to(300,800); c.line_to(1620,800); c.stroke()
            for i in range(6): a=e+.7+i*.32; butelka(c,420+i*216,796,430-40*(i%2),GL if u<a+.3 else MUT,q,.95*(1-ss(u,a,a+.35)))
    f.add(t,26,.35); return fin(f)
def czwartek(u,d,C):
    f=tlo('w',0); L=["CZWARTEK","PIĄTEK","SOBOTA","NIEDZIELA","PONIEDZIAŁEK"]
    def t(c):
        for i in range(5):
            p=eo(u,.05+i*.06,.4+i*.06); x=140+i*335; on=eo(u,C[1]+i*.22,C[1]+.25+i*.22) if i<4 else 0; box(c,x,330,300,440,RED if i<4 else GL,(.10+.16*on)*p,(.25+.75*on if i<4 else .9)*p); tx(c,L[i],x+150,410,54,TXT if i<4 else GL,p,mx=260)
            if i<4 and on>0: butelka(c,x+150,740,290*(.9+.1*on),RED,on,.8)
            if i==4: tx(c,"„NIE PIJĘ”",x+150,600,70,GL,p,mx=260)
        wj(c,"„DZIŚ JESZCZE MOGĘ”",W/2,210,120,TXT,eo(u,C[0]-.3,C[0])); wj(c,"4 DNI POZWOLENIA",W/2,930,110,RED,eo(u,C[2],C[2]+.3))
    f.add(t,26,.35); return fin(f)
def apka(u,d,C):
    """telefon z licznikiem dni"""
    f=tlo('w',0); X=960; tt=C; v=0
    for t_,n in zip(C[:4],(21,22,23,31)):
        if u>=t_: v=n; la=t_
    fin_=ss(u,C[4],C[4]+.3)
    def t(c):
        p=eo(u,.05,.45); rr(c,X-245,90+(1-p)*80,490,900,64); c.set_source_rgba(.07,.065,.06,p); c.fill_preserve(); c.set_source_rgba(*GL,p); c.set_line_width(9); c.stroke(); rr(c,X-60,118+(1-p)*80,120,24,12); c.set_source_rgba(*MUT,.4*p); c.fill()
        tx(c,"BEZ ALKOHOLU",X,235,52,MUT,p); z=(min(v,30)/30) if v else .62; P(c,MUT,.25*p,26); c.new_path(); c.arc(X,500,178,0,7); c.stroke(); P(c,GL,p,26); c.arc(X,500,178,-pi/2,-pi/2+2*pi*z); c.stroke()
        if v: b=1+.25*max(0,1-(u-la)/.25); tx(c,str(min(v,30)) if v!=31 else "30",X,560,190*b,GL if v!=31 else TXT,1); tx(c,"dni",X,625,46,MUT,1,fo=SS3,b=True,sp=0)
        for i in range(30):
            x=X-172+(i%10)*38.3; y=742+(i//10)*40; q=(i<v) if v else i<18; rr(c,x-13,y-13,26,26,6); c.set_source_rgba(*(GL if q else MUT),(.95 if q else .2)*p); c.fill()
        if fin_>0: rr(c,X-185,860,370,92,46); c.set_source_rgba(*GL,fin_); c.fill(); tx(c,"KONIEC",X,928,62,INK,fin_)
        wj(c,"ZŁY",330,560,190,RED,eo(u,.15,.45)*(1-fin_)); wj(c,"ODLICZA",1560,560,150,TXT,eo(u,C[0]-.7,C[0]-.4)*(1-fin_)); wj(c,"UDAŁO",330,560,190,GL,fin_); wj(c,"SIĘ?",1560,560,190,GL,fin_)
    f.add(t,26,.35); return fin(f)
def kara(u,d,C):
    """po lewej krata, po prawej nagroda w swietle"""
    f=tlo('w',0); a,b=C[0]-.2,C[1]-.2; q=eo(u,b,b+.5); X=1430
    def sw(c):
        if q<=0: return
        for i in range(14): an=i*pi/7+u*.18; c.move_to(X,560); c.line_to(X+620*cos(an-.09),560+620*sin(an-.09)); c.line_to(X+620*cos(an+.09),560+620*sin(an+.09)); c.close_path(); gr=cairo.RadialGradient(X,560,60,X,560,470); gr.add_color_stop_rgba(0,1,.78,.25,.42*q); gr.add_color_stop_rgba(1,1,.7,.2,0); c.set_source(gr); c.fill()
    f.add(sw,30,.3); f.people(lambda c: R.sit(c,470,FL,430,1,None,.7),GL,eo(u,.05,.4))
    def t(c):
        p=eo(u,a,a+.4)
        P(c,MUT,.9*p,14); 
        for i in range(8): x=225+i*72; c.move_to(x,290); c.line_to(x,lerp(290,FL,p)); c.stroke()
        c.move_to(205,290); c.line_to(750,290); c.move_to(205,FL); c.line_to(750,FL); c.stroke(); wj(c,"BEZ ALKOHOLU",478,190,76,TXT,eo(u,.1,.4)); wj(c,"KARA",478,1000,150,RED,p)
        if q>0: butelka(c,X,790,460,GL,q,.8); P(c,RED,q,16); c.move_to(X-69,640); c.line_to(X+69,640); c.stroke(); c.new_path(); c.arc(X-24,618,24,0,7); c.stroke(); c.arc(X+24,618,24,0,7); c.stroke(); wj(c,"ALKOHOL",X,190,76,TXT,q); wj(c,"NAGRODA",X,1000,150,GL,q)
    f.add(t,24,.35); return fin(f)
def lampki(u,d,C):
    f=tlo('w',0)
    def t(c):
        p=eo(u,.05,.5); P(c,MUT,.5*p,10); c.new_path(); c.arc(W/2,1000,760,pi*1.08,pi*1.92); c.stroke(); k=eo(u,.1,.4)*(1-ss(u,C[0]-.4,C[0]-.1)); wj(c,"TO NIE TEST Z DIAGNOZĄ",W/2,210,110,TXT,k); wj(c,"TRZY LAMPKI",W/2,210,140,GL,eo(u,C[0],C[0]+.3))
        for i in range(3):
            a=C[0]+.25+i*.35; q=ss(u,a,a+.15); x=W/2+(i-1)*400; y=620-(60 if i==1 else 0); bl=.82+.18*sin(u*7+i*1.6); c.new_path(); c.arc(x,y,128,0,7); c.set_source_rgba(.09,.08,.07,p); c.fill_preserve(); c.set_source_rgba(*(AMB if q>0 else MUT),(.35+.65*q*bl)*p); c.set_line_width(10); c.stroke()
            if q>0: c.arc(x,y,112,0,7); c.set_source_rgba(1,.58,.08,.85*q*bl); c.fill()
            tx(c,str(i+1),x,y+58,160,INK if q>.5 else MUT,p)
    f.add(t,46,.6); return fin(f)
def stol(u,d,C):
    """czlowiek przy stole, naprzeciw butelka siedzi na krzesle; licznik 19"""
    f=tlo('c'); a,b=C[0],C[1]; TY=640
    f.people(lambda c: R.sit(c,520,FL,500,1,(760,TY-6),.35),GL,eo(u,.0,.3))
    def t(c):
        p=eo(u,.05,.4); P(c,GL,p,12); c.move_to(660,TY); c.line_to(1260,TY); c.stroke(); P(c,GL,p,9); c.move_to(720,TY); c.line_to(700,FL); c.move_to(1200,TY); c.line_to(1220,FL); c.stroke()
        q=eo(u,b-.2,b+.4); P(c,MUT,.8*p,9); c.move_to(1500,FL-320); c.line_to(1500,FL); c.move_to(1500,FL-145); c.line_to(1350,FL-145); c.line_to(1350,FL); c.stroke(); butelka(c,1424,FL-148,400,RED,max(.28*p,q),.8)
        wj(c,"„JESZCZE 19 DNI”",W/2,210,130,TXT,eo(u,a+.4,a+.8)*(1-ss(u,b-.3,b))); wj(c,"SIEDZI Z TOBĄ PRZY STOLE",W/2,210,120,RED,eo(u,b+.5,b+.9))
    f.add(t,26,.4); return fin(f)
def meta(u,d,C):
    """biegnie do mety, na mecie butelka"""
    f=tlo('w'); a,b=C[0],C[1]; X=1480; x=lerp(240,1130,ss(u,0,b+.4)); s=1-ss(u,b+.2,b+.6)
    def t(c):
        for i in range(30): z=150+i*42; c.rectangle(z,FL+34,24,8); c.set_source_rgba(*MUT,.5); c.fill()
        p=eo(u,a-.4,a); P(c,TXT,p,12); c.move_to(X-170,FL); c.line_to(X-170,300); c.move_to(X+170,FL); c.line_to(X+170,300); c.stroke()
        for i in range(12):
            for j in range(3): c.rectangle(X-186+i*31,230+j*31,31,31); c.set_source_rgba(*(TXT if (i+j)%2 else INK),p); c.fill()
        q=eo(u,b,b+.3); butelka(c,X,FL,420*(.85+.15*q),RED,q,.85) if q>0 else None
        wj(c,"META",700,230,190,GL,eo(u,a,a+.3)*(1-ss(u,b-.2,b+.1))); wj(c,"A NA MECIE…",700,230,150,RED,q)
    f.add(t,24,.35); idz(f,x,400,u*8*(s>.1)+1.57*(s<=.1),1.5*s); return fin(f)
def uciszal(u,d,C):
    """cztery glosy; butelka je scisza; znika - rosna"""
    f=tlo('c',0); s0,w0,z0,g0=C[0],C[1],C[2],C[3]; L=["LĘK","WSTYD","SAMOTNOŚĆ","NUDA"]; wt=[w0,w0+.5,w0+1.05,w0+2.3]; zn=ss(u,z0+.4,z0+1.1); gl=ss(u,g0-.1,g0+.8)
    PZ=[(440,390),(1480,390),(440,860),(1480,860)]
    def t(c):
        p=eo(u,.05,.5); 
        if zn<1: butelka(c,W/2,900-40*zn,620,GL,p*(1-zn),.8)
        for i,(x,y) in enumerate(PZ):
            q=eo(u,wt[i],wt[i]+.3)
            if q<=0: continue
            jt=gl*6*sin(u*31+i*2); sz=lerp(lerp(92,104,zn),190 if i!=2 else 150,gl); tx(c,L[i],x+jt,y,sz,(lerp(.62,1,gl),lerp(.6,.36,gl),lerp(.56,.28,gl)) if gl>0 else TXT if u-wt[i]<.5 else MUT,q,mx=800)
            if gl>0:
                for k in range(3): r=150+k*60+((u*120)%60); P(c,RED,.30*gl*max(0,1-r/360),6); sg=1 if x<W/2 else -1; c.arc(x,y-50,r*1.5,(-.35 if sg>0 else pi-.35),(.35 if sg>0 else pi+.35)); c.stroke()
        wj(c,"CO ON CI ZAŁATWIAŁ?",W/2,170,104,TXT,eo(u,s0-1.2,s0-.9)*(1-ss(u,z0,z0+.3))); wj(c,"ALKOHOL ZNIKNĄŁ. ONE ZOSTAŁY.",W/2,170,96,TXT,eo(u,z0+.9,z0+1.3)*(1-ss(u,g0-.3,g0))); wj(c,"GŁOŚNIEJ",W/2,640,210,GL,eo(u,g0+.4,g0+.7),mx=560)
    f.add(t,28,.4); return fin(f)
def piwo(u,d,C):
    """nie mysl o piwie; czerwony krzyzyk"""
    f=tlo('w',0); a,b,e,g_=C[0],C[1],C[2],C[3]; k=ss(u,e,e+2.4)
    def t(c):
        p=eo(u,.9,1.5); h=lerp(430,760,k)*(1+.01*sin(u*2)); kufel(c,lerp(1290,960,ss(u,b,b+.8)),lerp(840,985,k),h,u,p); iks(c,lerp(1290,960,ss(u,b,b+.8)),lerp(840,985,k)-h*.5,h*.46,cl((u-g_)/.5),RED,34)
        q=1-ss(u,b-.3,b); wj(c,"NIE MYŚL",140,480,210,TXT,eo(u,.2,.5)*q,-1,mx=760); wj(c,"O PIWIE",140,720,210,GL,eo(u,1.2,1.5)*q,-1,mx=760)
        wj(c,"PLAN: „NIE PIĆ”",330,300,92,TXT,eo(u,b+.6,b+.9),mx=520); wj(c,"CAŁY DZIEŃ",1590,300,92,RED,eo(u,e+.3,e+.6),mx=520); wj(c,"O PICIU",1590,410,92,RED,eo(u,e+1.1,e+1.4),mx=520)
    f.add(t,30,.35); return fin(f)
def szwecja(u,d,C):
    """59 i 47 na 100; do czegos / od czegos"""
    f=tlo('w',0); n0,a,b,p1,p2=C
    def t(c):
        k=1-ss(u,a-.5,a-.2); n=int(1066*ss(u,n0-.3,n0+.9)); tx(c,f"{n}" if u>n0-.3 else "",W/2,600,360,GL,k*eo(u,n0-.3,n0)); tx(c,"OSÓB Z POSTANOWIENIAMI",W/2,740,84,TXT,k*eo(u,n0+.6,n0+1)); sm(c,"różne postanowienia, nie tylko o alkoholu",W/2,815,46,MUT,k*eo(u,n0+2.6,n0+3))
        for X,ti,pp,v,l1,l2,col in ((520,a,p1,59,"DO CZEGOŚ","kierunek",GL),(1400,b,p2,47,"OD CZEGOŚ","ucieczka",RED)):
            q=eo(u,ti,ti+.4)
            if q<=0: continue
            r=ss(u,pp-.3,pp+.9)
            for i in range(100):
                x=X-315+(i%20)*33; y=420+(i//20)*78; on=i<v*r; c.new_path(); c.arc(x,y,11,0,7); c.set_source_rgba(*(col if on else MUT),(1 if on else .25)*q); c.fill(); rr(c,x-12,y+14,24,36,9); c.fill()
            tx(c,l1,X,290,120,col,q); sm(c,l2,X,350,48,MUT,q)
            if r>0: tx(c,f"{round(v*r)}",X-20,1000,190,col,1,1); tx(c,"NA 100",X+10,1000,90,TXT,1,-1)
        sm(c,"po roku uważało, że się udało; Oscarsson i in., 2020",W/2,150,42,MUT,eo(u,a+.5,a+.9))
    f.add(t,24,.35); return fin(f)
def zeszyt(u,d,C):
    """jedno zdanie dziennie -> wzor -> niedziela"""
    f=tlo('w',0); q0,wz,a1,a2,e=C; k=ss(u,wz-1.4,wz-.7)
    def t(c):
        p=eo(u,.05,.5)*(1-k)
        if p>0:
            rr(c,420,190,1080,760,18); c.set_source_rgba(.95,.92,.84,p); c.fill(); 
            for i in range(8): c.rectangle(480,330+i*78,960,3); c.set_source_rgba(.3,.45,.7,.35*p); c.fill()
            c.rectangle(560,190,4,760); c.set_source_rgba(.8,.25,.2,.5*p); c.fill(); s="Kiedy mnie dziś ciągnęło?"; n=int(len(s)*cl((u-q0+.2)/1.1)); tx(c,"2. JEDNO ZDANIE DZIENNIE",960,150,80,GL,p); tx(c,s[:n],600,318,76,(.12,.14,.3),p,-1,fo="Cardo",b=True,sp=0); tx(c,"Po pracy. Znowu.",600,474,66,(.12,.14,.3),p*eo(u,q0+1.6,q0+2),-1,fo="Cardo",b=True,sp=0)
        if k>0:
            hot={(0,1),(0,3),(0,4),(1,0),(1,2),(1,4)}; H_=["PO PRACY","PO ROZMOWIE Z OJCEM","NIEDZIELA WIECZÓR"]; tt=[a1-1.1,a1,a2]; n_=ss(u,e-.3,e+.2)
            wj(c,"WZÓR",W/2,165,130,GL,k*(1-n_)); wj(c,"PROBLEMEM JEST NIEDZIELA",W/2,165,120,RED,n_)
            for i in range(7): tx(c,["PN","WT","ŚR","CZ","PT","SB","ND"][i],640+i*175,270,56,RED if i==6 and n_>0 else MUT,k)
            for r in range(4):
                for i in range(7):
                    z=eo(u,wz-1.0+.03*(r*7+i),wz-.7+.03*(r*7+i)); x=640+i*175; y=350+r*125; on=0; col=AMB
                    if i in (1,3) and (r+i)%2==0: on=ss(u,tt[0],tt[0]+.3)*.75
                    if (r,i) in ((0,5),(2,2)): on=ss(u,tt[1],tt[1]+.3)*.75
                    if i==6: on=ss(u,tt[2],tt[2]+.3); col=RED
                    dim=1-.7*n_*(i!=6); rr(c,x-70,y-45,140,98,16); c.set_source_rgba(*MUT,.16*z*dim); c.fill()
                    if on>0: rr(c,x-70,y-45,140,98,16); c.set_source_rgba(*col,on*dim); c.fill()
            for i in range(3): q=eo(u,tt[i],tt[i]+.3); tx(c,H_[i],90,420+i*150,58,(AMB,AMB,RED)[i],q,-1,mx=450)
    f.add(t,24,.3); return fin(f)
def dzien31(u,d,C):
    """30 kafli, 31. swieci, potem droga po horyzont"""
    f=tlo('w',0); a,b,e,g_=C; z=ss(u,e-.2,e+.9)
    def t(c):
        for i in range(30):
            q=eo(u,b-.2+i*.03,b+.1+i*.03) if u>b-.4 else .35*eo(u,.05+i*.01,.3+i*.01); x=130+(i%10)*126; y=330+(i//10)*130; rr(c,x,y,112,112,14); c.set_source_rgba(*MUT,(.13+.12*q)*(1-.5*z)); c.fill(); tx(c,str(i+1),x+56,y+72,48,TXT,(.35+.65*q)*(1-.55*z)); iks(c,x+56,y+56,34,q*(u>b-.2),GOLD,6,.7*(1-.5*z))
        p=eo(u,a,a+.35); s=1+.03*sin(u*4); X,Y=1620,515; rr(c,X-150*s,Y-150*s,300*s,300*s,30); c.set_source_rgba(*GL,p); c.fill(); tx(c,"31",X,Y+78,220,INK,p)
        if z>0:
            hy=800; c.move_to(W/2-900,H); c.line_to(W/2-14,hy); c.line_to(W/2+14,hy); c.line_to(W/2+900,H); c.close_path(); gr=cairo.LinearGradient(0,hy,0,H); gr.add_color_stop_rgba(0,1,.8,.3,.85*z); gr.add_color_stop_rgba(1,1,.7,.2,.12*z); c.set_source(gr); c.fill()
        wj(c,"WSZYSCY MÓWIĄ O 30",780,210,96,TXT,eo(u,b,b+.3)*(1-ss(u,e-.3,e))); wj(c,"A CO POTEM?",W/2,210,130,GL,eo(u,e,e+.3)*(1-ss(u,g_-.1,g_+.1))); wj(c,"CAŁE ŻYCIE",W/2,210,170,GL,eo(u,g_+.3,g_+.6))
    f.add(t,28,.4); return fin(f)
def przebranie(u,d,C):
    """kartka PONIEDZIALEK zaklada maske LUTY"""
    f=tlo('w',0); a,b,e=C; 
    def t(c):
        k=1-ss(u,b-.6,b-.2); wj(c,"STYCZEŃ",W/2,470,260,TXT,eo(u,.1,.4)*k); q=cl((u-a+1.0)/.4); P(c,RED,k*(q>0),26); 
        if q>0: c.move_to(520,395); c.line_to(520+880*q,395); c.stroke()
        wj(c,"„SPRÓBUJĘ OD LUTEGO”",W/2,720,130,GL,eo(u,a,a+.3)*k)
        p=eo(u,b-.1,b+.3)
        if p>0:
            z=ss(u,e,e+.7); X=W/2; c.save(); c.translate(X,0); rr(c,-420,250,840,600,26); c.set_source_rgba(.95,.92,.84,p); c.fill(); rr(c,-420,250,840,130,26); c.set_source_rgba(.8,.2,.14,p); c.fill()
            tx(c,"PONIEDZIAŁEK",0,650,180,INK,p,mx=760)
            if z>0:
                c.save(); c.translate(0,lerp(-760,0,z)); rr(c,-440,235,880,500,30); c.set_source_rgba(*GL,1); c.fill(); tx(c,"LUTY",0,620,330,INK,1); c.restore()
                P(c,INK,z,0.1); 
            c.restore(); wj(c,"WRÓCIŁ PONIEDZIAŁEK",W/2,165,110,TXT,p*(1-ss(u,e-.2,e))); wj(c,"TYLKO SIĘ PRZEBRAŁ",W/2,990,120,GL,eo(u,e+.4,e+.7))
    f.add(t,24,.3); return fin(f)
def dwalata(u,d,C):
    """droga 2 lata; z tych, ktorym sie udalo, ponad polowa sie potknela"""
    f=tlo('w'); a,b=C; T=ss(u,.2,d-.6); x=lerp(230,1690,T); pot=[.28,.55]
    def t(c):
        for i in range(25): z=i/24; c.rectangle(230+z*1460-3,FL+12,6,26 if i%12==0 else 14); c.set_source_rgba(*MUT,.7); c.fill()
        for z,s in ((0,"START"),(.5,"ROK"),(1,"DWA LATA")): tx(c,s,230+z*1460,FL+95,46,MUT,eo(u,a-.3,a+.1))
        for z in pot: X=230+z*1460; c.new_path(); c.move_to(X-34,FL); c.curve_to(X-26,FL-46,X+26,FL-46,X+34,FL); c.close_path(); c.set_source_rgba(*RED,1); c.fill()
        wj(c,"WŚRÓD TYCH, KTÓRYM SIĘ UDAŁO",W/2,190,92,TXT,eo(u,a+2.6,a+3)); wj(c,"PONAD POŁOWA SIĘ POTKNĘŁA",W/2,335,112,GL,eo(u,b-.8,b-.5)); sm(c,"co najmniej raz; Norcross i in., 1988",W/2,410,44,MUT,eo(u,b+.6,b+1))
    f.add(t,24,.35); ln=sum(max(0,1-abs(T-z-.012)/.03) for z in pot); idz(f,x,400,u*6.4,1.2); 
    return fin(f) if ln<=0 else fin(f)
def kartka(u,d,C):
    """kalendarz kartkowy leci do 13 stycznia 2020; potem cisza i PONIEDZIALEK"""
    f=tlo('w',0); a,b=C; z=ss(u,.2,2.6); n=int(z*26); X,Y=W/2,560; k=ss(u,b-.05,b+.15)
    def t(c):
        rr(c,X-330,Y-360,660,720,26); c.set_source_rgba(.95,.92,.84,1); c.fill(); rr(c,X-330,Y-360,660,150,26); c.set_source_rgba(.80,.20,.14,1); c.fill(); c.rectangle(X-330,Y-250,660,40); c.fill()
        m_=z>=1; ro=2027-int(z*7.01) if not m_ else 2020; tx(c,f"STYCZEŃ {ro}" if m_ else f"{ro}",X,Y-250,84,TXT,1); dd=13 if m_ else 1+(n*7)%28; tx(c,str(dd),X,Y+150,380,INK,1)
        for i in (-1,1): c.new_path(); c.arc(X+i*200,Y-360,22,0,7); c.set_source_rgba(*INK,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(7); c.stroke()
        if not m_:
            fr=(z*26)%1; c.save(); c.translate(X,Y-360); c.rotate(-.5*fr); c.translate(-X,-(Y-360)-500*fr*fr); rr(c,X-330,Y-210,660,570,20); c.set_source_rgba(.98,.95,.88,.9*(1-fr)); c.fill(); c.restore()
        tx(c,"?",X,Y+285,130,(.8,.2,.14),eo(u,2.9,3.2)*(1-k)*(.6+.4*sin(u*3)))
        if k>0: tx(c,"PONIEDZIAŁEK",X,Y+300,118,(.80,.20,.14),k,mx=600)
    f.add(t,30,.28); 
    if k>0: z2=1+.05*(1-ss(u,b,b+.5)); f.im=cv2.warpAffine(f.im,np.float32([[z2,0,X*(1-z2)],[0,z2,Y*(1-z2)]]),(W,H))
    return fin(f)
