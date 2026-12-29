"""python3 rolki.py NAZWA still|render – pionowe rolki z odcinka benzo"""
import sys,os,json; NM=sys.argv[1]; ARG=sys.argv[2:]; sys.argv=[sys.argv[0]]+ARG
sys.path.insert(0,'/home/claude/tt/v2'); os.chdir('/home/claude/benzo')
from silnik import *; import silnik, plansza as PL
PL.TYT['XA']="Odstawiasz benzodiazepiny i myślisz, że wariujesz?"
sin,cos,pi=math.sin,math.cos,math.pi
WD=[(a,b,w.strip()) for s in json.load(open('tr.json')) for a,b,w in s['w']]
rms=np.load('rms.npy'); on=rms>-42
POP={'oddziałkach,':'działkach,','Niecudowna':'Nie cudowna','wschodzić':'schodzić','by':'by','Móżdżek.':'móżdżek.'}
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
# ---- sceny (u, d, C)
def spacer(u,d,C):
    f=tlo(); x=lerp(300,420,u/d); ph=u*4.4; h=470; q=h/100
    def dz(c):
        for i in range(6):
            X=(i*290-u*80)%1740-250; P(c,MUT,.30,5); c.move_to(X,FL); c.line_to(X,FL-190-40*(i%3)); c.stroke(); c.arc(X,FL-250-40*(i%3),78+12*(i%2),0,7); c.stroke()
        for i in range(18): X=(i*90-u*80)%1620-200; c.rectangle(X,FL-66,8,66); c.set_source_rgba(*MUT,.2); c.fill()
    f.add(dz,18,.3); wx=x+345; wy=FL-165
    def wo(c):
        P(c,GL,1,8)
        c.arc(wx,wy-40,122,0,pi); c.close_path(); c.set_source_rgba(.05,.05,.05,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke()
        c.move_to(wx+122,wy-40); c.arc_negative(wx,wy-40,122,0,-pi*.62); c.line_to(wx,wy-40); c.close_path(); c.set_source_rgba(.10,.08,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke()
        c.move_to(wx-122,wy-40); c.line_to(x+27*q,FL-62*q); c.stroke()
        for o in (-76,76):
            c.new_path(); c.arc(wx+o,FL-39,39,0,7); c.stroke()
            for k in range(4): a=u*2.7+k*pi/2; c.move_to(wx+o,FL-39); c.line_to(wx+o+37*cos(a),FL-39+37*sin(a))
            c.set_line_width(4); c.stroke(); c.set_line_width(8); c.move_to(wx+o,FL-78); c.line_to(wx+o*.6,wy+68); c.stroke()
    f.add(wo,24,.45); s=sin(ph)*14; y=FL-abs(cos(ph))*6
    f.people(lambda c: fig(c,x,y,h,hands=((-1,(x+22*q,FL-60*q)),(1,(x+27*q,FL-62*q))),lean=2,feet=(-4-s,4+s)),GL,1.)
    def t(c):
        for i,(w,Y) in enumerate((("IDŹ",410),("ODDYCHAJ",590))):
            a=C[i]; p=eo(u,a,a+.2)
            if p>0: b=1+.05*max(0,sin((u-a)*pi*1.25+i*pi)); wj(c,w,W/2,Y,170*b,(TXT,GL)[i],p)
    f.add(t,28,.45); return f.im
def mozg(u,d,C):
    f=tlo(WARM,0); cx,cy,s=500,760,1.75; p=eo(u,C[1],C[1]+.4)
    def h(c):
        c.save(); c.translate(cx,cy); c.scale(s,s); c.new_path(); c.move_to(-60,230); c.curve_to(-70,150,-100,120,-150,60); c.curve_to(-220,-60,-170,-230,10,-240); c.curve_to(160,-245,215,-130,205,-40)
        c.line_to(240,40); c.curve_to(245,58,225,62,212,64); c.line_to(210,110); c.curve_to(205,150,170,150,120,146); c.line_to(120,230); c.set_source_rgba(.05,.05,.05,.8); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(5); c.stroke()
        P(c,MUT,.9,3.4); c.move_to(-120,20); c.curve_to(-170,-40,-130,-190,10,-195); c.curve_to(130,-195,170,-110,150,-50); c.curve_to(140,0,60,20,10,15); c.curve_to(-30,30,-80,40,-120,20); c.stroke()
        for k in range(6): c.move_to(-105+k*42,-20-18*(k%2)); c.curve_to(-120+k*42,-70,-70+k*40,-90,-90+k*42,-150+8*k); c.stroke()
        if p>0:
            c.translate(-78,52); g=1+.06*sin(u*6); c.scale(g,g*.72); c.new_path(); c.arc(0,0,52,0,7); c.set_source_rgba(*GL,.95*p); c.fill_preserve(); c.clip(); P(c,(.2,.13,0),p,4)
            for k in range(-3,4): c.arc(0,-60,80+k*13,.6,2.5); c.stroke()
        c.restore()
    f.add(h,40,.55); f.add(lambda c:(wj(c,"RÓWNOWAGA I RUCH",W/2,300,92,TXT,eo(u,C[0],C[0]+.3)) if u<C[1] else wj(c,"MÓŻDŻEK",W/2,312,96,GL,p),wj(c,"te leki działają też tutaj",W/2,1240,54,TXT,eo(u,C[2],C[2]+.3),fo="Source Sans 3",b=True)),26,.4); return f.im
def schody(u,d,C):
    f=tlo(WARM,0); r=eo(u,C[0],C[0]+.3) if C[0]<d else 0; k=min(6.99,u*2.0); i=int(k); fr=k-i
    def s(c):
        P(c,GL,1,8); c.move_to(60,FL)
        for j in range(8): q=eo(u,j*.08,.2+j*.08); X=60+j*130; Y=FL-j*88; c.line_to(X,Y-88*q); c.line_to(X+130*q,Y-88*q)
        c.stroke()
        if r>0: P(c,RED,r,20); c.move_to(210,470); c.line_to(210+660*r,470+640*r); c.stroke(); c.move_to(870,470); c.line_to(870-660*r,470+640*r); c.stroke()
    f.add(s,28,.45); e=ss(fr,.2,.8); x=60+(i+e)*130+60; x=min(x,60+6.6*130); y=FL-(min(i,5)+1+(e if i<6 else 0))*88
    if x<960: f.people(lambda c: fig(c,x,y-4,250),GL,1.)
    f.add(lambda c: wj(c,"KAŻDEGO DNIA WYŻEJ?" if not r else "TO NIE SCHODY",W/2,330,110,TXT if not r else RED,1),24,.4); return f.im
def fala(c,u,y,am,a=1.):
    c.new_path(); c.move_to(0,y+am*sin(-u*2.2)); X=0
    while X<W: X+=12; c.line_to(X,y+am*(sin(X/110-u*2.2)+.25*sin(X/43-u*3.1)))
    c.set_line_width(9); c.set_source_rgba(*GL,a); c.stroke_preserve(); c.line_to(W,H); c.line_to(0,H); c.close_path(); g=cairo.LinearGradient(0,y-150,0,H); g.add_color_stop_rgba(0,.95,.66,.12,.42*a); g.add_color_stop_rgba(1,.3,.16,0,.08); c.set_source(g); c.fill()
def morze(u,d,C):
    """fala zalewa i odchodzi"""
    f=tlo(WARM,0); z=ss(u,C[1],C[1]+1.1)*(1-ss(u,C[2],C[2]+1.2)); y=lerp(1150,690,z)
    f.add(lambda c:(P(c,MUT,.5,5),c.move_to(330,FL),c.line_to(750,FL),c.stroke()),14,.3)
    f.people(lambda c: fig(c,540,FL,430,hands=((-1,(500-40*z,FL-200-230*z)),(1,(580+40*z,FL-200-230*z)))),GL,1.)
    f.add(lambda c: fala(c,u,y,lerp(26,60,z)),40,.45)
    def t(c):
        if u<C[1]: wj(c,"TO JEST MORZE",W/2,360,150,GL,eo(u,C[0],C[0]+.3))
        elif u<C[2]: wj(c,"FALA ZALEWA…",W/2,360,130,TXT,eo(u,C[1],C[1]+.3))
        else: wj(c,"…I ODCHODZI",W/2,360,140,GL,eo(u,C[2],C[2]+.3))
    f.add(t,28,.45); return f.im
def okno(u,d,C):
    """okno ze swiatlem, herbata"""
    f=tlo(COLD); p=ss(u,.1,1.2); x,y,w,h=250,430,580,560
    def o(c):
        g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,1,.90,.62,.95*p); g.add_color_stop_rgba(1,1,.72,.25,.85*p); c.rectangle(x,y,w,h); c.set_source(g); c.fill()
        g=cairo.LinearGradient(0,y+h,0,FL+120); g.add_color_stop_rgba(0,1,.8,.4,.35*p); g.add_color_stop_rgba(1,1,.8,.4,0); c.move_to(x,y+h); c.line_to(x+w,y+h); c.line_to(x+w+140,FL+120); c.line_to(x-140,FL+120); c.close_path(); c.set_source(g); c.fill()
        P(c,GL,1,10); c.rectangle(x,y,w,h); c.stroke(); c.move_to(x+w/2,y); c.line_to(x+w/2,y+h); c.move_to(x,y+h*.42); c.line_to(x+w,y+h*.42); c.stroke(); c.set_line_width(14); c.move_to(x-40,y+h+8); c.line_to(x+w+40,y+h+8); c.stroke()
    f.add(o,60,.6*p+.2)
    def k(c):
        c.set_source_rgb(.04,.04,.04); X,Y=640,980; c.rectangle(X-62,Y-105,124,105); c.fill(); P(c,(.04,.04,.04),1,14); c.arc(X+66,Y-55,30,-1.4,1.4); c.stroke(); P(c,(.25,.16,.04),.8,6)
        for i in range(3): c.move_to(X-30+i*30,Y-125); c.curve_to(X-50+i*30+10*sin(u*3+i),Y-165,X-10+i*30,Y-190,X-30+i*30+12*sin(u*2.5+i),Y-235); c.stroke()
    f.over(k); f.add(lambda c:(wj(c,"GODZINA,",W/2,290,84,TXT,eo(u,C[0],C[0]+.3)) if u<C[1] else wj(c,"TO SIĘ NAZYWA: OKNO",W/2,330,130,GL,eo(u,C[1],C[1]+.3)),wj(c,"W KTÓREJ JEST NORMALNIE",W/2,392,80,GL,eo(u,C[0]+.5,C[0]+.8)) if u<C[1] else None),28,.4); return f.im
def scisza(u,d,C):
    """suwaki glosnosci: LEK i RADOSC opadaja razem"""
    f=tlo(WARM,0); z=ss(u,C[0],C[0]+1.4)
    def s(c):
        for i,(n,col) in enumerate((("LĘK",RED),("RADOŚĆ",GL),("BLISKOŚĆ",GL))):
            x=230+i*310; q=eo(u,i*.1,.3+i*.1); v=lerp(.92,.12,ss(u,C[0]+i*.35,C[0]+1.1+i*.35))
            rr(c,x-34,470,68,640,34); c.set_source_rgba(.10,.09,.08,q); c.fill_preserve(); P0=(c.set_source_rgba(*MUT,.6*q),c.set_line_width(4),c.stroke())
            hh=max(640*v,60); rr(c,x-34,1110-hh,68,hh,34); c.set_source_rgba(*col,(.35+.65*v)*q); c.fill(); c.new_path(); c.arc(x,1110-hh+34,50,0,7); c.set_source_rgba(*TXT,q); c.fill(); tx(c,n,x,1225,72,col,q*(.5+.5*v),mx=290)
        wj(c,"ONA ŚCISZA WSZYSTKO",W/2,340,118,TXT,eo(u,C[0],C[0]+.3))
    f.add(s,26,.4); return f.im
def tort(u,d,C):
    f=tlo(COLD)
    f.people(lambda c:(fig(c,745,FL,330,hands=((-1,(700,FL-300)),(1,(800,FL-310+12*sin(u*7))))),fig(c,925,FL,250,hands=((-1,(885,FL-235+10*sin(u*8))),(1,(968,FL-240))))),GL,1.)
    def t(c):
        P(c,GL,1,6); x,y=560,FL; c.rectangle(x-95,y-120,190,120); c.set_source_rgba(.06,.05,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke()
        for j in range(8): c.arc(x-84+j*24,y-120,12,0,pi); c.stroke()
        for j in (-50,0,50): c.move_to(x+j,y-120); c.line_to(x+j,y-175); c.stroke(); c.save(); c.translate(x+j,y-196); c.scale(9,19+3*sin(u*13+j)); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(1,.8,.35,1); c.fill(); c.set_source_rgba(*GL,1)
    f.add(t,34,.7); e=ss(u,.2,1.2)
    f.people(lambda c: fig(c,230,FL,540,lean=0),MUT,.62)
    f.add(lambda c:(c.move_to(375,430),c.line_to(445,470),c.line_to(445,FL+70),c.line_to(375,FL+30),c.close_path(),c.set_source_rgba(.75,.85,1,.20*e),c.fill_preserve(),c.set_source_rgba(.85,.92,1,.9*e),c.set_line_width(5),c.stroke()),36,.4)
    f.add(lambda c:(wj(c,"JESTEŚ,",W/2,310,105,TXT,eo(u,C[0],C[0]+.3)),wj(c,"JAKBY CIĘ NIE BYŁO",W/2,420,104,GL,eo(u,C[1],C[1]+.3))),24,.4); return f.im
def szyba(u,d,C):
    f=tlo(COLD); p=ss(u,C[1],C[1]+.5); f.people(lambda c: fig(c,280,FL,560),GL,.55+.45*p)
    f.people(lambda c:(fig(c,760,FL,470,hands=((-1,(690,FL-200)),(1,None))),fig(c,930,FL,300)),GL,1.); f.people(lambda c: fig(c,640,FL,270,hands=((-1,(590,FL-185)),(1,None))),GL,1.)
    def s(c):
        c.rectangle(0,480,W,H); c.clip(); c.move_to(440,500); c.line_to(530,540); c.line_to(530,FL+80); c.line_to(440,FL+30); c.close_path(); c.set_source_rgba(.75,.85,1,.22*(1-.6*p)); c.fill_preserve(); c.set_source_rgba(.85,.92,1,.9); c.set_line_width(5); c.stroke()
        if p>0:
            rnd=random.Random(5); P(c,TXT,.95,4)
            for k in range(13):
                an=k*2*pi/13+rnd.random()*.3; x,y=485,800; c.move_to(x,y)
                for j in range(5): L=80*p*rnd.uniform(.6,1.3); x=cl(x+cos(an)*L*.5,443,527); y+=sin(an)*L*1.4; an+=rnd.uniform(-.4,.4); c.line_to(x,y)
                c.stroke()
    f.add(s,40,.4)
    f.add(lambda c:(wj(c,"NIE ZŁY. NIE ZŁA.",W/2,295,100,TXT,eo(u,C[2],C[2]+.3)),wj(c,"ZA SZYBĄ",W/2,430,140,GL,eo(u,C[0],C[0]+.3))) if u<C[1] else wj(c,"SZYBA PĘKA",W/2,370,160,GL,p),26,.4); return f.im
def koperta(u,d,C):
    f=tlo(WARM); p=ss(u,.1,.6); o=ss(u,C[0],C[0]+.5); w=ss(u,C[0]+.25,C[0]+1.1); x,y=W/2,1010; b,h=330,210
    def k(c):
        P(c,GL,1,8); c.translate(0,(1-p)*300)
        c.move_to(x-b,y-h); c.line_to(x,y-h-230*o+(1-o)*190); c.line_to(x+b,y-h); c.set_source_rgba(.07,.06,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke() if o>.3 else c.new_path()
        if w>0:
            Y=y-h+40-430*w; c.save(); c.rectangle(0,0,W,y+h); c.clip(); rr(c,x-235,Y,470,560,14); c.set_source_rgba(.96,.94,.88,1); c.fill(); tx(c,"TWÓJ LEK",x,Y+100,74,(.06,.06,.06),1)
            for i,(s_,t) in enumerate((("co to jest",1),("co robi",2),("jak bezpiecznie zejść",3),("pogadaj z lekarzem",4))):
                q=eo(u,C[min(i+1,len(C)-1)],C[min(i+1,len(C)-1)]+.25); tx(c,s_,x,Y+185+i*68,46,(.10,.10,.10),q,fo="Source Sans 3",b=True,mx=420)
            c.restore()
        P(c,GL,1,8); c.move_to(x-b,y-h); c.line_to(x-b,y+h); c.line_to(x+b,y+h); c.line_to(x+b,y-h); c.line_to(x,y+20); c.close_path(); c.set_source_rgba(.09,.075,.05,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke()
        if o<.3: c.move_to(x-b,y-h); c.line_to(x,y+20); c.line_to(x+b,y-h); c.close_path(); c.set_source_rgba(.07,.06,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.stroke()
    f.over(k); f.add(lambda c: wj(c,"ZWYKŁA BROSZURA",W/2,330,120,TXT,eo(u,C[0],C[0]+.3)),24,.4); return f.im
def badanie(u,d,C):
    f=tlo(WARM,0)
    def t(c):
        for s,(y0,n,ti,w,col) in enumerate(((330,5,C[0],"BEZ BROSZURY",MUT),(810,27,C[1],"Z BROSZURĄ",TXT))):
            a=1. if s==0 else eo(u,C[2],C[2]+.3)
            tx(c,w,290,y0,70,col,a,mx=420); m=ss(u,ti,ti+.03*n+.2)
            for i in range(100):
                X=90+(i%25)*37.5; Y=y0+60+(i//25)*82; o=i<n; q=eo(u,ti+i*.03,ti+.25+i*.03) if o else 0; c.set_source_rgba(*(GL if q>0 else MUT),max(.32,q)*a); k=1+.4*sin(min(1,q)*pi); c.new_path(); c.arc(X,Y,10*k,0,7); c.fill(); rr(c,X-12*k,Y+14,24*k,38,10); c.fill()
            if u>ti: tx(c,f"{round(n*m)} NA 100",780,y0+10,150 if s else 110,GL if s else TXT,1,mx=520)
        tx(c,"tyle osób przestało brać w pół roku",W/2,1262,48,TXT,eo(u,.2,.5),fo="Source Sans 3",b=True)
    f.add(t,24,.4); return f.im
F='F'
# nazwa: zakresy zrodla, haczyk, [(slowo/czas zrodla, scena, cue...)]
R_={
'x1':([(.55,21.2),(206.38,215.9),(228.92,234.3)],["SZEDŁEM Z WÓZKIEM","I MUSIAŁEM PAMIĘTAĆ O ODDECHU"],[(0,F),(4.15,spacer,8.7,10.3),(15.9,F),(206.38,mozg,208.3,211.4,214.3),(228.92,F)]),
'x2':([(408.45,445.3)],["BYŁO JUŻ LEPIEJ","I NAGLE ZNOWU DNO?"],[(0,F),(409.9,schody,900),(414.4,F),(420.75,schody,421.0),(422.0,morze,422.1,424.0,427.2),(428.15,F),(432.0,okno,432.7,443.35)]),
'x3':([(497.0,528.95)],["BIERZESZ TABLETKI NA SPOKÓJ","I NIC NIE CZUJESZ?"],[(0,F),(502.45,scisza,502.6),(505.7,F),(507.9,tort,511.9,512.5),(514.45,F),(516.85,szyba,522.7,526.3,519.9)]),
'x4':([(679.6,721.5)],["JEDNA BROSZURA Z POCZTY","ZMIENIŁA WIĘCEJ, NIŻ MYŚLISZ"],[(0,F),(686.6,koperta,689.2,691.0,692.0,692.5,694.1),(696.6,F),(700.15,badanie,705.4,708.45,707.0),(711.2,F)]),
}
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
    return END+50 if t>800 else END
PL_=[(m(p[0]),p[1],[m(x) for x in p[2:]]) for p in PLAN]; CUTS=[p[0] for p in PL_][1:]
if not os.path.exists(f'{NM}-czysty.mov'):
    fc="".join(f"[{i}:v]crop=664:830:543:250,fps=30,scale=1080:1350:flags=lanczos,setsar=1[v{i}];[{i}:a]highpass=f=65,afade=t=in:d=0.008,afade=t=out:st={b-a-.008:.3f}:d=0.008[a{i}];" for i,(a,b) in enumerate(SG))
    fc+="".join(f"[v{i}][a{i}]" for i in range(len(SG)))+f"concat=n={len(SG)}:v=1:a=1[v][a];[a]acompressor=threshold=-24dB:ratio=2.2:attack=12:release=180,loudnorm=I=-14:TP=-1.5:LRA=9[al];[v]hqdn3d=1.2:1:3:3,curves=all='0/0 0.12/0.10 0.6/0.60 1/0.95',colorbalance=rh=.02:bh=-.03[vv]"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*sum([["-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i","film.mp4"] for a,b in SG],[]),"-filter_complex",fc,"-map","[vv]","-map","[al]","-c:v","libx264","-preset","veryfast","-crf","14","-g","15","-c:a","pcm_s16le","-ar","48000",f"{NM}-czysty.mov"],check=True)
T=Twarz(NM)
# napisy ze slow
SL=[]
for a,b,w in WD:
    if any(A-.35<=a<B-.05 for A,B in ZAK):
        t=m(a); 
        for x,y,q in MP:
            if x-.35<a<x: t=q
        w=POP.get(w,w)
        if w=='by' and SL and SL[-1][1]=='jak': SL[-1]=(SL[-1][0],'jakby',SL[-1][2]); continue
        SL.append((t,w,a))
if NM=='x1': SL=[(0.,'Szedłem',0)]+SL if not SL[0][1].startswith('Szed') else SL
CAP=[];g=[]
KROT={'się','na','w','z','i','a','to','do','co','że','jak','o','po','za','ta','te','nie','ona','jest'}
for i,(t,w,a) in enumerate(SL):
    g.append((w,t)); nx=len(" ".join(x for x,_ in g))+1+(len(SL[i+1][1]) if i+1<len(SL) else 99)
    if w[-1] in '.,?!:' or len(g)==4 or nx>18 or (i+1<len(SL) and SL[i+1][0]-t>.9):
        ws=[(x.strip('.,:„”').upper(),y) for x,y in g]; hi=max(ws,key=lambda z:(z[0].lower() not in KROT,len(z[0])))[0]; CAP.append((g[0][1]-.04,ws,hi)); g=[]
CAP=[(max(a,0),b,c) for a,b,c in CAP]
def marek(t,i,k,t0,t1):
    z=(1.02 if k%2==0 else 1.14)+.05*(t-t0)/max(t1-t0,1); f=Fr(twarz(T,i,z,cy=900))
    if k==0 and t0==0:
        n=[100,100]
        def d(c):
            for j,l in enumerate(HOOK):
                font(c,"Anton",100); w=tw(c,l,1); s=100*min(1,930/w); pudelko(c,l,300+j*132,s,1,TXT if j==0 else GL)
        f.over(d)
    return f.im
def frame(i):
    t=i/FPS
    if t>=END: return PL.plansza('XA',t-END,i)
    k=max(j for j,p in enumerate(PL_) if p[0]<=t+1e-6); t0,s,C=PL_[k]; t1=PL_[k+1][0] if k+1<len(PL_) else END
    im=marek(t,i,k//2,t0,t1) if s==F else s(t-t0,t1-t0,[x-t0 for x in C]); im=ruch(im,t,CUTS); f=Fr(im)
    def d(c):
        napis(c,t,CAP,1420); font(c,"Source Sans 3",34,True); c.set_source_rgba(1,1,1,.75); text(c,"KTO TY JESTEŚ?",W/2,150,3)
        rr(c,W/2-390,1560,780,64,14); c.set_source_rgba(.03,.03,.03,.72); c.fill(); tx(c,"Nie odstawiaj leków sam. Zawsze z lekarzem.",W/2,1604,38,TXT,.95,fo="Source Sans 3",b=True)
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
