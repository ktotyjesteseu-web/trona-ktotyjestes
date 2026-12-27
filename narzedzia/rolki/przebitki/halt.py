from silnik import *
import os
NM='halt'; DUR=20.2; END=18.15
if not os.path.exists(f'{NM}-czysty.mov'): tnij(NM)
T=Twarz(NM)
CAP=[(0,[("SPRAWDŹ",0),("CZEGO",.4)],"SPRAWDŹ"),(.52,[("CZEGO CI",.4),("BRAKUJE",.9)],"BRAKUJE"),(1.86,[("JEST TAKIE",1.88),("PROSTE",2.3),("SŁOWO",3.3)],"SŁOWO"),(3.78,[],""),
 (4.46,[("PO ANGIELSKU",4.5),("ZNACZY",6.1)],"ANGIELSKU"),(6.68,[("STOP",6.84)],"STOP"),(7.62,[("ALE TO",7.64),("SKRÓT",8.78)],"SKRÓT"),(9.2,[],""),
 (12.32,[("CZYLI",12.32),("CZY JESTEM",12.48)],"CZYLI"),(13.12,[("GŁODNY",13.16)],"GŁODNY"),(14.26,[("ZŁY",14.3)],"ZŁY"),(15.52,[("SAMOTNY",15.56)],"SAMOTNY"),(16.86,[("CZY",16.9),("ZMĘCZONY",17.0)],"ZMĘCZONY"),(18.12,[],"")]
CAP[0]=(0,[("SPRAWDŹ",0)],"SPRAWDŹ"); CAP[1]=(.40,[("CZEGO CI",.4),("BRAKUJE",.9)],"BRAKUJE")
CUTS=[3.76,7.62,9.2,12.32,13.12,14.26,15.52,16.86,18.12]
def podloga(f,a=.55): f.add(lambda c:(c.rectangle(0,FL,W,3),c.set_source_rgba(*GOLD,a),c.fill()),20,.6)
# --- ikony w zlotych kolach
def ik(c,k,x,y,r,a=1.,on=1.):
    c.save(); c.translate(x,y); s=r/60; c.scale(s,s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.arc(0,0,60,0,7); c.set_source_rgba(.05,.05,.05,.85*a); c.fill_preserve(); col=GL if on else MUT; c.set_source_rgba(*col,a); c.set_line_width(5); c.stroke()
    if k==0:
        c.new_path(); c.arc(0,4,24,0,7); c.stroke(); c.arc(0,4,13,0,7); c.set_line_width(3); c.stroke(); c.set_line_width(5); c.move_to(-38,-22); c.line_to(-38,30); c.move_to(38,-22); c.line_to(38,30); c.stroke(); c.move_to(-45,-22); c.line_to(-45,-6); c.line_to(-31,-6); c.line_to(-31,-22); c.stroke()
    if k==1:
        c.move_to(8,-38); c.line_to(-18,6); c.line_to(2,6); c.line_to(-8,38); c.line_to(20,-8); c.line_to(0,-8); c.close_path(); c.stroke()
    if k==2:
        c.arc(0,-16,12,0,7); c.stroke(); c.new_sub_path(); c.arc(0,30,24,math.pi,2*math.pi); c.stroke()
    if k==3:
        c.rectangle(-32,-17,56,34); c.stroke(); c.move_to(32,-6); c.line_to(32,6); c.stroke(); c.rectangle(-25,-10,11,20); c.fill()
    c.restore()
def s_halt(t):
    """postac idzie do butelki; HALT; znak stop zatrzymuje ja"""
    f=Fr(cv2.add(BASE,WARM)); podloga(f); u=t-3.76
    stop=ss(t,6.72,6.95); w=1-ss(t,6.72,6.9); x=lerp(150,400,cl((t-3.9)/2.9)); ph=(t-3.76)*7; st=math.sin(ph)*14*w; y=FL-abs(math.cos(ph))*7*w
    cx=850; f.add(lambda c: liquid(c,cx,560,FL,165,56,860,t,1),50,.5); f.add(lambda c: glass(c,cx,560,FL,165,56),36,.6)
    h=520; hd=lerp(0,1,ss(t,6.8,7.1))
    f.people(lambda c: fig(c,x,y,h,hands=((-1,(x-68+st*2.5,FL-240)),(1,(lerp(x+72-st*2.5+30*w,x+96,hd),lerp(FL-250,FL-400,hd)))),lean=2.5*w-1.5*hd,feet=(-4-st*w,4+st*w)),GL,1.)
    # litery
    k=1-ss(t,6.5,6.7)
    def lit(c):
        for i,ch in enumerate("HALT"):
            p=eo(t,3.80+i*.07,3.98+i*.07); 
            if p<=0: continue
            q=1+.9*(1-p); font(c,"Anton",300); w_=c.text_extents(ch)[4]; X=W/2+(i-1.5)*205
            c.save(); c.translate(X,500-(1-k)*120); c.scale(q,q); c.set_source_rgba(*GL,p*k); c.move_to(-w_/2,0); c.show_text(ch); c.restore()
    if k>0: f.add(lit,44,.55)
    if t>6.70:
        p=eo(t,6.72,6.92); z=lerp(2.2,1,p); wob=math.sin((t-6.9)*22)*math.exp(-max(0,t-6.9)*6)*.06*(t>6.9)
        def zn(c):
            c.translate(610,560); c.rotate(wob); c.scale(z,z); r=165
            c.new_path()
            for i in range(8): a=math.pi/8+i*math.pi/4; c.line_to(r*math.cos(a),r*math.sin(a))
            c.close_path(); c.set_source_rgba(.20,.04,.03,.96*p); c.fill_preserve(); c.set_source_rgba(*RED,p); c.set_line_width(12); c.stroke()
            font(c,"Anton",128); c.set_source_rgba(*TXT,p); text(c,"STOP",0,48,3)
        f.add(lambda c:(c.set_source_rgba(*RED,p),c.set_line_width(9),c.move_to(610,725),c.line_to(610,FL),c.stroke()),20,.5); f.add(zn,40,.6)
    return f.im
ROWS=[("H","UNGRY","GŁODNY",9.42),("A","NGRY","ZŁY",10.46),("L","ONELY","SAMOTNY",11.04),("T","IRED","ZMĘCZONY",11.76)]
def s_skrot(t):
    f=Fr(cv2.add(BASE,WARM))
    def d(c):
        for i,(a,b,pl,s) in enumerate(ROWS):
            y=560+i*245; q=eo(t,9.2+i*.05,9.4+i*.05); p=eo(t,s-.04,s+.22); on=t>=s-.04
            ik(c,i,170,y-82,70,q,on)
            font(c,"Anton",210); c.set_source_rgba(*(GL if on else MUT),q*(1 if on else .55)); c.move_to(290,y); c.show_text(a); X=290+c.text_extents(a)[4]+6
            if p>0:
                font(c,"Anton",118); c.save(); c.rectangle(X,y-220,760*p,260); c.clip(); c.set_source_rgba(*TXT,1); c.move_to(X,y-0); c.show_text(b); c.restore()
                font(c,"Source Sans 3",46,True); c.set_source_rgba(*GL,p); c.move_to(X+4,y-122); c.show_text(pl)
    f.add(d,30,.45); return f.im
def s_glod(t):
    f=Fr(cv2.add(BASE,WARM)); podloga(f); u=t-13.12
    f.people(lambda c: sit(c,360,FL,640,1,(590,975+3*math.sin(t*20)),head=.35),GL,1.)
    def st(c): c.set_source_rgb(.03,.03,.03); c.rectangle(500,1000,470,18); c.fill_preserve(); c.set_source_rgba(*GOLD,.95); c.set_line_width(4); c.stroke(); [ (c.move_to(x,1020),c.line_to(x,FL),c.stroke()) for x in (530,940)]
    f.over(st)
    def tal(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*GL,1); c.set_line_width(6)
        for rx,ry in ((130,24),(80,13)): c.save(); c.translate(755,978); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); c.stroke()
        # puste mysli: danie, ktore znika
        a=.55+.45*math.sin(u*9); c.set_dash([14,14]); c.arc(755,640,150,0,7); c.set_source_rgba(*MUT,.9); c.set_line_width(5); c.stroke(); c.set_dash([])
        for r,(x,y) in ((12,(690,850)),(18,(712,812))): c.arc(x,y,r,0,7); c.stroke()
        ik(c,0,755,640,112,a)
    f.add(tal,28,.6); return f.im
def s_zly(t):
    u=t-14.26; f=Fr(cv2.add(BASE,R.radial(W/2,820,900,(.42,.08,.04)))); podloga(f); j=random.Random(int(t*30)); a=9*math.exp(-u*1.2)+3; x=W/2+j.uniform(-a,a); y=FL; h=820; k=h/100
    f.people(lambda c: fig(c,x,y,h,hands=((-1,(x-9*k,y-94*k)),(1,(x+9*k,y-94*k))),feet=(-9,9),lean=0),RED,1.)
    def d(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*RED,1); c.set_line_width(9); hy=y-h+7*k
        for i in range(7):
            an=-math.pi*(.12+i*.127); r0=135+14*math.sin(t*30+i*2); r1=r0+58+22*math.sin(t*24+i*3); c.move_to(x+r0*math.cos(an),hy+r0*math.sin(an)); c.line_to(x+r1*math.cos(an),hy+r1*math.sin(an)); c.stroke()
        for sx in (-1,1):
            X=W/2+sx*385; Y=620; q=.35+.65*(int(t*11+sx)%2); c.set_source_rgba(1,.75,.4,q); c.move_to(X+20,Y-150); c.line_to(X-45,Y+15); c.line_to(X+15,Y+5); c.line_to(X-25,Y+170); c.stroke()
    f.add(d,34,.8); return f.im
def s_sam(t):
    u=t-15.52; f=Fr(cv2.add(BASE,COLD)); podloga(f,.35)
    for i,x in enumerate((90,235,850,1000)):
        X=x+(-1 if x<500 else 1)*u*38; f.people(lambda c: fig(c,X,FL-70,560+(i%2)*34,lean=(-1.5 if x<500 else 1.5)),MUT,.42)
    def sn(c):
        g=cairo.LinearGradient(0,300,0,FL); g.add_color_stop_rgba(0,1,.85,.5,.34); g.add_color_stop_rgba(1,1,.8,.4,.04); c.move_to(500,300); c.line_to(580,300); c.line_to(790,FL); c.line_to(290,FL); c.close_path(); c.set_source(g); c.fill()
    f.add(sn,40,.5); f.people(lambda c: sit(c,520,FL,500,1,(610,FL-175),head=.85),GL,1.); return f.im
def s_zme(t):
    u=t-16.86; f=Fr(cv2.add(BASE,COLD)); podloga(f); dn=ss(t,17.0,17.8)
    f.people(lambda c: sit(c,400,FL,700,1,(600,lerp(985,996,dn)),head=lerp(.35,1.0,dn)),GL,.95)
    def st(c): c.set_source_rgb(.03,.03,.03); c.rectangle(530,1010,440,18); c.fill_preserve(); c.set_source_rgba(*GOLD,.95); c.set_line_width(4); c.stroke(); c.move_to(940,1030); c.line_to(940,FL); c.stroke()
    f.over(st)
    def d(c):
        X,Y=610,430; lv=lerp(.5,.10,ss(t,16.9,17.7)); col=GL if lv>.2 else RED; c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.rectangle(X,Y,310,150); c.set_source_rgba(*col,1); c.stroke(); c.rectangle(X+318,Y+48,20,54); c.fill()
        c.rectangle(X+16,Y+16,278*lv,118); c.set_source_rgba(*col,1 if lv>.2 else .5+.5*math.sin(t*16)); c.fill()
        for i in range(3):
            p=(u*.75+i*.33)%1; font(c,"Anton",60+i*16); c.set_source_rgba(*TXT,.9*math.sin(p*math.pi)); text(c,"Z",560+i*62+p*24,740-i*48-p*40)
    f.add(d,34,.6); return f.im
def s_kon(t):
    f=Fr(cv2.add(BASE,WARM)); 
    def d(c):
        q=eo(t,18.12,18.4); font(c,"Anton",128); c.set_source_rgba(*TXT,q); text(c,"KTÓRE Z NICH",W/2,470+(1-q)*30,1.5); c.set_source_rgba(*GL,q); text(c,"CZUJESZ DZIŚ?",W/2,625+(1-q)*30,1.5)
        for i,pl in enumerate(("GŁÓD","ZŁOŚĆ","SAMOTNOŚĆ","ZMĘCZENIE")):
            p=eo(t,18.25+i*.09,18.5+i*.09); X=300+(i%2)*480; Y=850+(i//2)*300; b=1+.05*math.sin(t*7-i*1.3)*(t>18.7)
            ik(c,i,X,Y,96*p*b+.01,p); font(c,"Anton",56); c.set_source_rgba(*TXT,p); text(c,pl,X,Y+170,1)
        r=eo(t,18.75,19.0); font(c,"Source Sans 3",54,True); c.set_source_rgba(*GL,r); text(c,"Napisz w komentarzu",W/2,1440)
    f.add(d,30,.4); return f.im
def marek(t,i):
    if t<3.76: z=lerp(1.0,1.05,t/1.86) if t<1.86 else lerp(1.10,1.16,cl((t-1.86)/1.9))
    elif t<9.2: z=lerp(1.0,1.06,cl((t-7.62)/1.6))
    else: z=lerp(1.10,1.15,cl((t-12.32)/.8))
    im=twarz(T,i,z); f=Fr(im)
    if t<3.76:
        def d(c):
            pudelko(c,"4 RZECZY, KTÓRE BUDZĄ",300,92,1 if t<.02 else 1); pudelko(c,"GŁÓD ALKOHOLU",428,112,1)
        f.over(d)
        def e(c):
            for k in range(4): p=eo(t,.35+k*.16,.6+k*.16); ik(c,k,W/2+(k-1.5)*190,1528,62*p+.01,p)
        if t>.35: f.over(e)
    elif t<9.2:
        def d(c):
            for k,ch in enumerate("HALT"):
                p=eo(t,7.75+k*.12,7.95+k*.12); font(c,"Anton",190); X=W/2+(k-1.5)*160; c.set_source_rgba(.04,.04,.04,.8*p); text(c,ch,X+5,376+6); c.set_source_rgba(*GL,p); text(c,ch,X,376-(1-p)*40)
                c.rectangle(X-45,404,90*p,8); c.fill()
        f.over(d)
    return f.im
def frame(i):
    t=i/FPS
    if t<3.76 or 7.62<=t<9.2 or 12.32<=t<13.12: im=marek(t,i)
    elif t<7.62: im=s_halt(t)
    elif t<12.32: im=s_skrot(t)
    elif t<14.26: im=s_glod(t)
    elif t<15.52: im=s_zly(t)
    elif t<16.86: im=s_sam(t)
    elif t<18.12: im=s_zme(t)
    else: im=s_kon(t)
    im=ruch(im,t,CUTS); f=Fr(im)
    def d(c):
        napis(c,t,CAP,1420); font(c,"Source Sans 3",34,True); c.set_source_rgba(1,1,1,.75); text(c,"KTO TY JESTEŚ?",W/2,150,3)
    f.over(d); return koniec(f.im,i)
if __name__=='__main__':
    if sys.argv[1]=='still':
        L=[cv2.resize(frame(int(float(a)*FPS)),(405,720),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]
        while len(L)%6: L.append(L[0]*0)
        cv2.imwrite('kadry.jpg',cv2.vconcat([cv2.hconcat(L[k:k+6]) for k in range(0,len(L),6)]))
    elif sys.argv[1]=='czesc': czesc(NM,frame,*map(int,sys.argv[2:5]))
    else:
        w=szum(.38,500,5000,.085); ef=[(c-.16,w) for c in CUTS]+[(3.8,uderz(.42)),(6.88,uderz(.5,50)),(14.3,uderz(.34,46))]+[(s,pyk(.05,900+i*150)) for i,(_,_,_,s) in enumerate(ROWS)]+[(18.3+i*.09,pyk(.05,1000+i*120)) for i in range(4)]
        dzwiek(NM,DUR,ef); render(NM,frame,DUR)
