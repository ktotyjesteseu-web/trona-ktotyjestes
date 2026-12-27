import cairocffi as cairo, numpy as np, cv2, math, sys, subprocess, json, random
sys.path.insert(0,'/home/claude/ebook')
from warianty import limb, bottle_path
W,H,FPS=1080,1920,30
DUR=29.4; N=int(DUR*FPS)
GOLD=(0.88,0.66,0.0); GL=(1.0,0.78,0.16); TXT=(0.965,0.955,0.93); MUT=(0.72,0.70,0.65); AMB=(0.96,0.58,0.10)
D='/home/claude/rolka-przewodnik/'
cl=lambda x,a=0.,b=1.: max(a,min(b,x))
def ss(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def eo(t,a,b): x=cl((t-a)/(b-a)); return 1-(1-x)**3
lerp=lambda a,b,x:a+(b-a)*x
def surf(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return s,cairo.Context(s)
def buf(s): s.flush(); return np.ndarray((H,W,4),np.uint8,s.get_data())
class FE:
    def __init__(s,c): s.c=c
    def new_sub_path(s): s.c.fill(); s.c.new_sub_path()
    def __getattr__(s,k): return getattr(s.c,k)
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))
def blur(im,r):
    q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); k=r//4*2+1
    return cv2.resize(cv2.GaussianBlur(q,(k,k),0),(W,H),interpolation=cv2.INTER_LINEAR)
def radial(cx,cy,r,col):
    y,x=np.mgrid[0:H//4,0:W//4].astype(np.float32); d=np.hypot(x*4-cx,(y*4-cy))/r
    m=np.clip(1-d,0,1)**2; a=(m[...,None]*np.array(col[::-1],np.float32)*255)
    return cv2.resize(a,(W,H)).clip(0,255).astype(np.uint8)
BASE=np.full((H,W,3),11,np.uint8)
WARM=radial(W/2,1000,1000,(0.20,0.14,0.06)); COLD=radial(W/2,900,950,(0.05,0.065,0.09)); SUN=radial(820,900,900,(0.62,0.40,0.10))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
VIG=(np.clip(1-(((xx/W-.5)**2)*.9+((yy/H-.5)**2)*.7)*.9,.5,1)*255).astype(np.uint8)[...,None].repeat(3,2)
rng=np.random.default_rng(3); GR=[rng.integers(0,9,(H,W,1),dtype=np.uint8).repeat(3,2) for _ in range(6)]

# ---------- postacie
def fig(c,x,foot,h,hands=((-1,None),(1,None)),lean=0.,feet=(-4.,4.),knee=1.):
    """u=h/100; lean – przesuniecie barkow w poziomie (w u); feet – x stop (u) wzgledem x"""
    u=h/100; hipx=x; hy=foot-48*u; sx=x+lean*u; sy=foot-84*u; nk=sy-2*u
    c.new_sub_path(); c.arc(sx+lean*.18*u,foot-h+7*u+abs(lean)*.12*u,7*u,0,2*math.pi); c.close_path()
    sw=10.5*u; hw=7.6*u
    c.new_sub_path(); c.move_to(sx-3*u,nk); c.line_to(sx+3*u,nk); c.curve_to(sx+sw*.75,nk+u,sx+sw,nk+2*u,sx+sw,sy+6*u)
    c.curve_to(lerp(sx,hipx,.5)+sw*.9,(sy+hy)/2,hipx+hw,hy-6*u,hipx+hw,hy+3*u); c.line_to(hipx-hw,hy+3*u)
    c.curve_to(hipx-hw,hy-6*u,lerp(sx,hipx,.5)-sw*.9,(sy+hy)/2,sx-sw,sy+6*u); c.curve_to(sx-sw,nk+2*u,sx-sw*.75,nk+u,sx-3*u,nk); c.close_path()
    for i,f in enumerate(feet):
        s=-1 if i==0 else 1; hx=hipx+s*3.7*u; fx=x+f*u; ky=(hy+foot)/2; kx=(hx+fx)/2+knee*abs(f-s*4)*.18*u
        limb(c,hx,hy+u,kx,ky,3.9*u,3.3*u); limb(c,kx,ky,fx,foot-3*u,3.3*u,2.7*u)
    for s,p in hands:
        px,py=p if p else (sx+s*13*u,foot-46*u)
        ax=sx+s*(sw-2.6*u); ay=sy+4*u; mx=(ax+px)/2+s*2.5*u; my=(ay+py)/2+4*u
        limb(c,ax,ay,mx,my,3.1*u,2.7*u); limb(c,mx,my,px,py,2.7*u,2.4*u)
def sit(c,x,foot,h,d=1,hand=None,head=0.):
    """siedzi, patrzy w strone d; head – opuszczenie glowy"""
    u=h/100; hy=foot-27*u; sx=x+d*5*u; sy=hy-34*u
    c.new_sub_path(); c.arc(sx+d*(3+head*5)*u,sy-11*u+head*6*u,7*u,0,2*math.pi); c.close_path()
    c.new_sub_path(); c.arc(x,hy-.5*u,7.6*u,0,2*math.pi); c.close_path()
    limb(c,x,hy,sx,sy+5*u,7.8*u,8.6*u); limb(c,sx,sy+2*u,sx+d*(2+head*3)*u,sy-5*u+head*4*u,3.4*u,3*u)
    limb(c,x,hy,x+d*23*u,hy-u,4.6*u,4*u); limb(c,x+d*23*u,hy-u,x+d*24*u,foot-3*u,3.8*u,3*u)
    if hand:
        px,py=hand; ax=sx+d*2*u; ay=sy+6*u; mx=(ax+px)/2-d*1*u; my=max(ay,py)+4*u
        limb(c,ax,ay,mx,my,3.2*u,2.8*u); limb(c,mx,my,px,py,2.8*u,2.4*u)

class Fr:
    """klatka: dodawanie swiatla + sylwetki"""
    def __init__(s,bg): s.im=bg.copy()
    def add(s,draw,g=26,k=.9):
        q,c=surf(); draw(c); b=buf(q); rgb=b[:,:,:3].copy(); a=b[:,:,3:4]
        s.im=cv2.add(s.im,cv2.convertScaleAbs(blur(rgb,g),alpha=k)) if g else s.im
        s.im=cv2.add(cv2.multiply(s.im,255-cv2.merge([a]*3),scale=1/255),rgb)
    def over(s,draw):
        q,c=surf(); draw(c); b=buf(q); s.im=cv2.add(cv2.multiply(s.im,255-cv2.merge([b[:,:,3]]*3),scale=1/255),b[:,:,:3].copy())
    def people(s,draw,col=GL,k=1.,fill=9,w=None):
        q=cairo.ImageSurface(cairo.FORMAT_A8,W,H); c=cairo.Context(q); f=FE(c); draw(f); c.fill(); q.flush()
        m=np.ndarray((H,q.get_stride()),np.uint8,q.get_data())[:,:W].copy()
        ring=cv2.subtract(cv2.dilate(m,K),m); full=cv2.merge([cv2.max(m,ring)]*3)
        cc=np.array(col[::-1],np.float32)*k
        rim=(ring[...,None].astype(np.float32)*cc).clip(0,255).astype(np.uint8)
        s.im=cv2.multiply(s.im,255-full,scale=1/255); s.im=cv2.add(s.im,rim)
        s.im=cv2.add(s.im,blur(rim,44))
        return m

def font(c,n,sz,b=False,it=False): c.select_font_face(n,cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if b else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(sz)
def tw(c,t,sp=0): return sum(c.text_extents(ch)[4] for ch in t)+sp*(len(t)-1)
def text(c,t,x,y,sp=0,al=0):
    x-=tw(c,t,sp)*(.5 if al==0 else 0 if al<0 else 1)
    for ch in t: c.move_to(x,y); c.show_text(ch); x+=c.text_extents(ch)[4]+sp

# ---------- napisy zsynchronizowane
CAP=[ # (start, koniec, [(slowo, t)], podkreslone)
 (0.0,2.15,[("„MUSI",0),("SIĘGNĄĆ",0),("DNA”",0)],"DNA”"),
 (2.2,3.85,[("MOŻE",2.28),("SŁYSZYSZ",2.48),("TO",2.92),("OD LAT",3.06)],"OD LAT"),
 (3.9,6.1,[("A W DOMU",3.96),("NIC SIĘ",4.64),("NIE ZMIENIA",5.2)],"NIE ZMIENIA"),
 (6.15,8.75,[("NIE ZMUSISZ",6.22),("BLISKIEJ OSOBY",6.82),("DO TRZEŹWOŚCI",7.58)],"NIE ZMUSISZ"),
 (8.85,10.45,[("ALE MOŻESZ",8.96),("PRZESTAĆ",9.42),("CZEKAĆ",9.94)],"PRZESTAĆ"),
 (10.5,13.25,[("I ZACZĄĆ OD TEGO,",10.5),("CO ZALEŻY",11.74),("OD CIEBIE",12.28)],"OD CIEBIE"),
 (13.35,15.0,[("NAPISAŁEM O TYM",13.4),("PRZEWODNIK",14.12)],"PRZEWODNIK"),
 (18.55,21.05,[("PRAWIE 70 STRON",18.62),("CZYSTEJ WIEDZY",20.02)],"CZYSTEJ WIEDZY"),
 (21.1,23.2,[("KOSZTUJE MNIEJ",21.14),("NIŻ BUTELKA",21.82),("DOBREJ WHISKY",22.5)],"DOBREJ WHISKY"),
 (23.22,25.85,[("I MNIEJ NIŻ",23.24),("JEDNA SESJA",24.26),("TERAPEUTYCZNA",24.9)],"JEDNA SESJA"),
]
def captions(c,t,y=1375):
    for a,b,ws,hi in CAP:
        if not(a<=t<b): continue
        out=1-ss(t,b-.12,b) if b>2.2 else 1
        lh=134; n=len(ws) if len(ws)<4 else 0
        if a==0.0: lines=[("„MUSI SIĘGNĄĆ",0,TXT),("DNA”",0,GL)]; 
        elif len(ws)==4: lines=[("MOŻE SŁYSZYSZ TO",2.28,TXT),("OD LAT",3.06,GL)]
        else: lines=[(w,s,GL if w==hi else TXT) for w,s in ws]
        for i,(w,s,col) in enumerate(lines):
            p=eo(t,s-.04,s+.16) if a else 1
            if p<=0: continue
            sz=112 if len(w)<14 else 92
            font(c,"Anton",sz); 
            if tw(c,w,1.5)>940: sz*=940/tw(c,w,1.5); font(c,"Anton",sz)
            yy_=y+i*lh+(1-p)*26
            c.set_source_rgba(0,0,0,.55*p*out); text(c,w,W/2+3,yy_+5,1.5)
            c.set_source_rgba(*col,p*out); text(c,w,W/2,yy_,1.5)

# ---------- sceny
rnd=random.Random(4); BUB=[(rnd.uniform(-1,1),rnd.random(),rnd.uniform(3,11),rnd.uniform(.12,.35)) for _ in range(60)]
def glass(c,cx,top,bot,bw,nw,a=1.,lw=5):
    bottle_path(c,cx,top,bot,bw,nw); c.set_source_rgba(1,1,1,.09*a); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgba(.95,.96,1,.95*a); c.set_line_width(lw); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); x=cx-bw+38; y0=top+(bot-top)*.42; y1=top+(bot-top)*.86
    g=cairo.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,1,1,1,0); g.add_color_stop_rgba(.35,1,1,1,.55*a); g.add_color_stop_rgba(1,1,1,1,0)
    c.move_to(x,y0); c.line_to(x,y1); c.set_source(g); c.set_line_width(15); c.stroke()
def liquid(c,cx,top,bot,bw,nw,lv,t,a=1.):
    c.save(); bottle_path(c,cx,top,bot,bw,nw); c.clip(); c.move_to(cx-bw-20,lv)
    for i in range(int(cx-bw-20),int(cx+bw+30),12): c.line_to(i,lv+7*math.sin(i/46+t*2.4)+3*math.sin(i/21-t*3))
    c.line_to(cx+bw+30,bot+10); c.line_to(cx-bw-20,bot+10); c.close_path()
    g=cairo.LinearGradient(0,lv,0,bot); g.add_color_stop_rgba(0,.90,.55,.10,.62*a); g.add_color_stop_rgba(1,.30,.13,.0,.92*a); c.set_source(g); c.fill()
    c.move_to(cx-bw-20,lv)
    for i in range(int(cx-bw-20),int(cx+bw+30),12): c.line_to(i,lv+7*math.sin(i/46+t*2.4)+3*math.sin(i/21-t*3))
    c.set_source_rgba(1,.88,.55,.85*a); c.set_line_width(4); c.stroke(); c.restore()

def s1(t):
    f=Fr(cv2.add(BASE,WARM)); cx,top,bot,bw,nw=W/2,-420,1235,400,150; lv=330
    def bott(c):
        liquid(c,cx,top,bot,bw,nw,lv,t)
        for bx,ph,r,sp in BUB:
            y=bot-30-((ph+t*sp)%1)*(bot-lv-50); c.arc(cx+bx*340+8*math.sin(t*3+ph*9),y,r,0,7); c.set_source_rgba(1,.85,.5,.5); c.set_line_width(2.5); c.stroke()
    f.add(bott,60,.45)
    y=lerp(560,1225,1-(1-cl(t/1.55))**1.6); h=430; sw=math.sin(t*2.2)*10
    up=(1-ss(t,1.1,1.6)); u=h/100
    f.people(lambda c: fig(c,cx+sw,y,h,hands=((-1,(cx+sw-lerp(15,26,up)*u,y-lerp(46,104,up)*u)),(1,(cx+sw+lerp(15,24,up)*u,y-lerp(46,108,up)*u))),feet=(-6+math.sin(t*4)*2*up,6-math.sin(t*4)*2*up)),GL,.95)
    f.add(lambda c: glass(c,cx,top,bot,bw,nw),40,.6)
    if t>1.45:
        p=ss(t,1.45,2.2)
        def dust(c):
            c.save(); c.translate(cx,1222); c.scale(1,.13); c.arc(0,0,60+300*p,0,7); c.restore(); c.set_source_rgba(1,.8,.4,.7*(1-p)); c.set_line_width(5); c.stroke()
        f.add(dust,24,.8)
    return f.im

def s2(t):
    u=t-2.2; day=(u*1.55)%1; yr=2018+min(8,int(max(0,(t-2.45))/.40))
    nz=.5+.5*math.cos(day*2*math.pi); f=Fr(cv2.addWeighted(cv2.add(BASE,COLD),nz,cv2.add(BASE,WARM),1-nz,0)); fl=1235
    def room(c):
        c.set_line_width(4); c.set_source_rgba(*GOLD,.75); c.rectangle(120,330,300,340); c.stroke(); c.move_to(270,330); c.line_to(270,670); c.move_to(120,500); c.line_to(420,500); c.set_line_width(3); c.stroke()
        c.save(); c.rectangle(122,332,296,336); c.clip(); a=math.pi*(1.15-day*1.3); 
        c.arc(270+190*math.cos(a),700-330*math.sin(a),34,0,7); c.set_source_rgba(1,.82,.35,1); c.fill()
        a2=a+math.pi*1.0; c.arc(270+190*math.cos(a2),700-330*math.sin(a2),26,0,7); c.set_source_rgba(.75,.82,.95,.9); c.fill(); c.restore()
        c.set_source_rgba(*GOLD,.55); c.rectangle(0,fl,W,3); c.fill()
        font(c,"Anton",150); c.set_source_rgba(*GL,1); text(c,str(yr),760,560,6)
        font(c,"Source Sans 3",36,True); c.set_source_rgba(*MUT,1); text(c,"ROK PO ROKU",760,620,4)
    f.add(room,30,.7)
    sh=1.2*math.sin(t*1.6)
    f.people(lambda c: sit(c,760,fl,620,-1,(640,955+sh),head=.55+.03*math.sin(t*1.5)),GL,.9)
    f.people(lambda c: fig(c,205,fl,600,hands=((-1,(170,960)),(1,(236,962))),lean=1.5),GL,.55)
    f.people(lambda c: fig(c,345,fl,330,hands=((-1,(300,1090)),(1,(388,1090)))),GL,.55)
    def table(c):
        c.set_source_rgb(.03,.03,.03); c.rectangle(440,985,270,16); c.fill_preserve(); c.set_source_rgba(*GOLD,.95); c.set_line_width(4); c.stroke()
        for x in (462,688): c.move_to(x,1003); c.line_to(x,fl); c.stroke()
    f.over(table)
    lv=lerp(850,958,day)
    def small(c):
        c.translate(560,982); c.scale(.30,.30); liquid(c,0,-790,0,190,62,(lv-982)/.30,t); glass(c,0,-790,0,190,62,1,13)
    f.add(small,30,.8)
    return f.im

def s3(t,settle=0.):
    f=Fr(cv2.add(BASE,COLD)); fl=1235; push=.5+.5*math.sin((t-6.2)*5.2); e=1-settle
    j=(push*3+rnd.uniform(-1.4,1.4))*e
    cx,top,bot,bw,nw=700+j,430,fl,235,78
    f.add(lambda c: (c.rectangle(0,fl,W,3),c.set_source_rgba(*GOLD,.55),c.fill()),20,.6)
    f.add(lambda c: liquid(c,cx,top,bot,bw,nw,930,t,.9),50,.5)
    f.people(lambda c: sit(c,cx+45,fl-14,430,-1,(cx-25,fl-190),head=.8),AMB,.8)
    f.add(lambda c: glass(c,cx,top,bot,bw,nw),36,.6)
    ln=lerp(30-push*3,0,settle); x=lerp(255-push*10,300,settle); hx=cx-bw-6
    h1=(lerp(hx,x+95,settle),lerp(880,955,settle)); h2=(lerp(hx,x-85,settle),lerp(985,955,settle))
    f.people(lambda c: fig(c,x,fl,620,hands=((-1,h2),(1,h1)),lean=ln*.82,feet=(lerp(-24,-4,settle),lerp(-7,4,settle))),GL,1.)
    if e>.3:
        def strain(c):
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(5)
            for i,a in enumerate((-2.5,-2.1,-1.7)):
                r=66+push*10; c.move_to(445+r*math.cos(a),650+r*math.sin(a)); c.line_to(445+(r+34)*math.cos(a),650+(r+34)*math.sin(a)); c.set_source_rgba(*GL,.9*push*e); c.stroke()
        f.add(strain,16,.7)
    return f.im

def s4(t):
    if t<9.75: return s3(t,ss(t,8.85,9.6))
    g=ss(t,9.75,12.6); f=Fr(cv2.addWeighted(cv2.add(BASE,COLD),1-g,cv2.add(cv2.add(BASE,WARM),SUN),g,0)); fl=1235; pan=ss(t,9.75,11.9)*760
    def sun(c):
        y=lerp(1330,900,ss(t,10,13)); c.save(); c.rectangle(0,0,W,fl); c.clip(); c.arc(800,y,150,0,7); c.set_source_rgba(1,.80,.32,.95*g); c.fill()
        for i in range(12):
            a=i*math.pi/6+t*.12; c.move_to(800+185*math.cos(a),y+185*math.sin(a)); c.line_to(800+(235+18*math.sin(t*3+i))*math.cos(a),y+(235+18*math.sin(t*3+i))*math.sin(a)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1,.8,.32,.75*g); c.set_line_width(8); c.stroke()
        c.restore(); c.rectangle(0,fl,W,3); c.set_source_rgba(*GOLD,.7); c.fill()
    f.add(sun,80,.8)
    cx=700-pan
    if cx>-300:
        f.add(lambda c: liquid(c,cx,430,fl,235,78,930,t,.9),50,.4); f.people(lambda c: sit(c,cx+45,fl-14,430,-1,(cx-25,fl-190),head=.8),AMB,.8); f.add(lambda c: glass(c,cx,430,fl,235,78),36,.5)
    w=ss(t,9.75,9.95)*(1-ss(t,11.75,12.0)); ph=(t-9.75)*7.2; st=math.sin(ph)*13*w; x=lerp(300,430,ss(t,9.75,11.9)); y=fl-abs(math.cos(ph))*7*w
    kx=lerp(1180,650,ss(t,10.7,11.95)); kw=(1-ss(t,11.8,12.05)); ks=math.sin(t*10)*11*kw
    jn=ss(t,11.85,12.3); m=((x+kx)/2+4,fl-262)
    h1=(lerp(x+82+st*3,m[0],jn),lerp(958,m[1],jn))
    f.people(lambda c: fig(c,x,y,620,hands=((-1,(x-82+st*3,958)),(1,h1)),lean=1.5*w,feet=(-4-st*w,4+st*w)),GL,1.)
    f.people(lambda c: fig(c,kx,fl-abs(math.sin(t*10))*5*kw,360,hands=((-1,(lerp(kx-46,m[0],jn),lerp(1075,m[1],jn))),(1,(kx+46+ks,1075))),feet=(-4-ks*.8,4+ks*.8)),GL,1.)
    return f.im

BOOK=None
def book(t):
    global BOOK
    if BOOK is None: BOOK=cv2.imread(D+'ksiazka.png')
    z=lerp(1.0,1.12,ss(t,13.3,18.6)); bw,bh=BOOK.shape[1],BOOK.shape[0]; s=z*W/bw*1.02
    cx,cy=bw*.5,bh*.485; M=np.float32([[s,0,W/2-cx*s],[0,s,H*.375-cy*s]])
    im=cv2.warpAffine(BOOK,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    p=(t-13.7)/1.5
    if 0<p<1:
        d=np.abs((xx*.9+yy*.35)/(W+300)-p*1.3); m=(np.clip(1-d/.12,0,1)**2*60*np.clip(blur(im,24)[:,:,2]/70.,0,1)).astype(np.uint8); im=cv2.add(im,cv2.merge([(m*.55).astype(np.uint8),(m*.8).astype(np.uint8),m]))
    return im
def s5(t):
    im=book(t); a=ss(t,13.25,13.75); im=cv2.convertScaleAbs(im,alpha=a)
    f=Fr(im)
    def dk(c):
        g=cairo.LinearGradient(0,1180,0,1440); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.84*a); c.rectangle(0,1180,W,760); c.set_source(g); c.fill()
    f.over(dk)
    if t>14.95:
        def d(c):
            p=eo(t,15.05,15.3); q=eo(t,15.92,16.15); r=ss(t,16.8,17.2); o=1-ss(t,18.4,18.55)
            font(c,"Anton",112); c.set_source_rgba(*TXT,p*o); text(c,"PIJE I NIE CHCE",W/2,1420+(1-p)*24,1.5)
            font(c,"Anton",124); c.set_source_rgba(*GL,q*o); text(c,"SIĘ LECZYĆ",W/2,1550+(1-q)*24,2)
            font(c,"Cardo",64,it=True); c.set_source_rgba(*TXT,r*o); text(c,"Co może zrobić rodzina",W/2,1640)
        f.over(d)
    return f.im

PAG=None
def s6(t):
    global PAG
    if PAG is None:
        subprocess.run(['pdftoppm','-r','72','-png','/home/claude/ebook/ebook.pdf',D+'pg']); import glob
        PAG=[cv2.resize(cv2.imread(p),(560,792),interpolation=cv2.INTER_AREA) for p in sorted(glob.glob(D+'pg-*.png'))]; PAG.append(PAG.pop(57))
    im=cv2.add(BASE,WARM); u=cl((t-18.55)/2.0); pos=(1-(1-u)**2.2)*67
    k=int(pos); 
    for i in range(max(0,k-7),min(68,k+2)):
        d=pos-i; inn=cl(d+1); e=1-(1-inn)**3; r=random.Random(i); ang=r.uniform(-7,7); x=W/2+r.uniform(-26,26)+(1-e)*(900 if i%2 else -900); y=720+r.uniform(-18,18)+(1-e)*160
        pg=PAG[i]; M=cv2.getRotationMatrix2D((280,396),ang+(1-e)*25*(1 if i%2 else -1),1.12); M[0,2]+=x-280; M[1,2]+=y-396
        m=cv2.warpAffine(np.full((792,560),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR); sh=blur(m,60); im=cv2.multiply(im,cv2.merge([255-(sh*.45).astype(np.uint8)]*3),scale=1/255)
        wp=cv2.warpAffine(pg,M,(W,H),flags=cv2.INTER_LINEAR); im=cv2.add(cv2.multiply(im,cv2.merge([255-m]*3),scale=1/255),cv2.convertScaleAbs(wp,alpha=.90))
    return im

def scale_scene(t,a,b,right):
    """waga: przewodnik 49 zl kontra drozsza rzecz"""
    f=Fr(cv2.add(BASE,WARM)); p=eo(t,a+.35,a+1.0); wob=math.sin((t-a-.9)*6)*math.exp(-max(0,t-a-.9)*3)*.05*(t>a+.9)
    ang=.20*p+wob; cx,cy=W/2,470; L=330; lx,ly=cx-L*math.cos(ang),cy-L*math.sin(ang); rx,ry=cx+L*math.cos(ang),cy+L*math.sin(ang)
    def beam(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*GL,1); c.set_line_width(9); c.move_to(lx,ly); c.line_to(rx,ry); c.stroke(); c.arc(cx,cy,18,0,7); c.fill()
        c.set_line_width(7); c.move_to(cx,cy); c.line_to(cx,1235); c.stroke(); c.move_to(cx-130,1235); c.line_to(cx+130,1235); c.stroke()
        for x,y in ((lx,ly),(rx,ry)):
            c.set_line_width(3.5); c.move_to(x,y); c.line_to(x-145,y+470); c.move_to(x,y); c.line_to(x+145,y+470); c.stroke(); c.set_line_width(7); c.move_to(x-165,y+470); c.line_to(x+165,y+470); c.stroke()
    f.add(beam,34,.7)
    cov=cv2.resize(COV,(230,325),interpolation=cv2.INTER_AREA); x0=int(lx-115); y0=int(ly+470-6-325); f.im[y0:y0+325,x0:x0+230]=cov
    f.add(lambda c:(c.rectangle(x0,y0,230,325),c.set_source_rgba(*GL,.9),c.set_line_width(4),c.stroke()),20,.6)
    right(f,rx,ry+466,t)
    def lab(c):
        font(c,"Anton",78); c.set_source_rgba(*GL,1); text(c,"49 ZŁ",lx,ly+570,1)
    f.add(lab,24,.5); return f.im
def whisky(f,x,y,t):
    def d(c):
        def path():
            c.new_path(); c.move_to(x-26,y-330); c.line_to(x+26,y-330); c.line_to(x+26,y-262); c.curve_to(x+30,y-236,x+88,y-236,x+88,y-200); c.line_to(x+88,y-16); c.curve_to(x+88,y-4,x+82,y-2,x+74,y-2); c.line_to(x-74,y-2); c.curve_to(x-82,y-2,x-88,y-4,x-88,y-16); c.line_to(x-88,y-200); c.curve_to(x-88,y-236,x-30,y-236,x-26,y-262); c.close_path()
        c.save(); path(); c.clip(); g=cairo.LinearGradient(0,y-215,0,y); g.add_color_stop_rgba(0,.92,.55,.1,.8); g.add_color_stop_rgba(1,.4,.18,0,.95); c.rectangle(x-90,y-212,180,212); c.set_source(g); c.fill(); c.restore()
        path(); c.set_source_rgba(.95,.96,1,.95); c.set_line_width(5); c.stroke(); c.rectangle(x-31,y-364,62,36); c.set_source_rgba(*GL,.9); c.fill()
        c.rectangle(x-62,y-160,124,92); c.set_source_rgba(.04,.04,.04,.85); c.fill_preserve(); c.set_source_rgba(*GL,.9); c.set_line_width(3); c.stroke(); font(c,"Anton",36); text(c,"WHISKY",x,y-100,2)
    f.add(d,34,.6)
def sesja(f,x,y,t):
    f.people(lambda c: sit(c,x-88,y-4,265,1,(x-52,y-98)),GL,.9); f.people(lambda c: sit(c,x+88,y-4,265,-1,(x+52,y-98),head=.25),GL,.9)
    def d(c):
        c.set_source_rgba(*GL,.95); c.set_line_width(4)
        c.arc(x,y-322,36,0,7); c.stroke(); a=(t-23.2)*2.6-math.pi/2; c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x,y-322); c.line_to(x+25*math.cos(a),y-322+25*math.sin(a)); c.move_to(x,y-322); c.line_to(x+16*math.cos(a/12),y-322+16*math.sin(a/12)); c.stroke()
    f.add(d,24,.7)

COV=None; END=None
def s9(t):
    f=Fr(cv2.add(BASE,WARM)); p=eo(t,25.85,26.35); h=900; cv=cv2.resize(COVB,(int(h*COVB.shape[1]/COVB.shape[0]),h),interpolation=cv2.INTER_AREA)
    z=lerp(.93,1,p)*lerp(1,1.025,ss(t,26.3,29.4)); w2,h2=cv.shape[1]*z,h*z; M=np.float32([[z,0,W/2-w2/2],[0,z,690-h2/2]]); m=cv2.warpAffine(np.full(cv.shape[:2],255,np.uint8),M,(W,H)); g=blur(cv2.merge([(m*.02).astype(np.uint8),(m*.18).astype(np.uint8),(m*.28).astype(np.uint8)]),220)
    f.im=cv2.add(f.im,g); f.im=cv2.add(cv2.multiply(f.im,cv2.merge([255-m]*3),scale=1/255),cv2.warpAffine(cv,M,(W,H),flags=cv2.INTER_LINEAR))
    def d(c):
        c.rectangle(W/2-w2/2,690-h2/2,w2,h2); c.set_source_rgba(*GOLD,.8); c.set_line_width(3); c.stroke()
        q=eo(t,26.1,26.45); by=1240; bw=700; bh=118; r=bh/2; x=W/2-bw/2; c.new_path(); c.arc(x+r,by+r,r,math.pi/2,3*math.pi/2); c.arc(x+bw-r,by+r,r,-math.pi/2,math.pi/2); c.close_path(); c.set_source_rgba(*GL,q); c.fill()
        font(c,"Source Sans 3",52,True); c.set_source_rgba(.06,.06,.06,q); text(c,"Już dostępny · 49 zł · PDF",W/2,by+77)
        q=eo(t,26.35,26.7); font(c,"Anton",96); c.set_source_rgba(*TXT,q); text(c,"KTOTYJESTES.EU",W/2,1490,3)
        font(c,"Source Sans 3",34); c.set_source_rgba(*MUT,q); text(c,"Przemoc w domu? 112 · Niebieska Linia 800 120 002",W/2,1560)
    f.over(d); return f.im
def scene(t):
    if t<2.2: return s1(t)
    if t<6.17: return s2(t)
    if t<8.85: return s3(t)
    if t<13.25: return s4(t)
    if t<18.55: return s5(t)
    if t<21.1: return s6(t)
    if t<23.22: return scale_scene(t,21.1,23.22,whisky)
    if t<25.85: return scale_scene(t,22.6,25.85,sesja)
    return s9(t)
CUTS=[2.2,6.17,13.25,18.55,21.1,23.22,25.85]
def frame(i):
    t=i/FPS; im=scene(t)
    f=Fr(im)
    def d(c):
        if t<25.85 and not(13.25<=t<18.55):
            g=cairo.LinearGradient(0,1240,0,1420); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.rectangle(0,1240,W,680); c.set_source(g); c.fill()
        captions(c,t,1450 if 13.2<t<18.5 else 1375)
    f.over(d); im=f.im
    k=1.
    for q in CUTS:
        if q-.10<t<q: k=min(k,(q-t)/.10)
        elif q<=t<q+.12: k=min(k,(t-q)/.12+.05)
    if t>DUR-.45: k=min(k,(DUR-t)/.45)
    if k<1: im=cv2.convertScaleAbs(im,alpha=k)
    im=cv2.multiply(im,VIG,scale=1/255); return cv2.subtract(cv2.add(im,GR[i%6]),(4,4,4,0))
COVB=cv2.imread('/home/claude/ebook/okladka.jpg'); COV=COVB
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[2:]: cv2.imwrite(f'{D}st-{float(a):05.2f}.jpg',frame(int(float(a)*FPS)))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for i in range(a,min(b,N)): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
