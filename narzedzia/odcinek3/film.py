"""python3 film.py glowy | klatki out.jpg t.. | czesc k a b"""
import subprocess,time,sys,os
from plan import *
import sc3 as sc2; from sc3 import *; import kam as KK; from czysc import czysc
cv2.setNumThreads(1); N=int(round(DUR*F)); MS=372
SY='../sylwester/'
class Zr:
    def __init__(s,cmd,sh,t0): s.cmd=cmd; s.sh=sh; s.nb=int(np.prod(sh)); s.p=None; s.start(round(t0*F))
    def start(s,i):
        if s.p: s.p.kill(); s.p.wait()
        s.p=subprocess.Popen(s.cmd(i/F),stdout=subprocess.PIPE,bufsize=s.nb*2); s.n=i; s.f=None; s.i0=i
    def get(s,j):
        if s.f is not None and j==s.n-1: return s.f
        if j<s.n or j>s.n+50: s.start(j)
        while s.n<=j:
            b=s.p.stdout.read(s.nb)
            if len(b)<s.nb: return s.f
            s.f=np.frombuffer(b,np.uint8).reshape(s.sh); s.n+=1
        return s.f
WL=np.load('wall.npy'); WR=np.array([167.,173.,181.])
def bal(f,src):
    g=WR/WL[min(int(src*2),len(WL)-1)] if 0 else WR/np.array([np.interp(src*2,np.arange(len(WL)),WL[:,c]) for c in range(3)]); return cv2.LUT(f,(np.arange(256)[:,None]*g).clip(0,255).astype(np.uint8).reshape(256,1,3))
MM=np.memmap('mat.u8',np.uint8,'r').reshape(-1,540,960)
class Wej:
    def __init__(s,t0=0):
        s.v=Zr(lambda t:["ffmpeg","-v","error","-threads","2","-ss",f"{max(0,t-.004):.3f}","-i","film.mp4","-vf","fps=30:start_time=0,hqdn3d=1.5:1.2:3:3","-f","rawvideo","-pix_fmt","bgr24","-"],(1080,1920,3),t0)
    def get(s,t): j=round(t*F); return s.v.get(j),np.array(MM[min(j,len(MM)-1)])
if len(sys.argv)>1 and sys.argv[1]=="glowy":
    o=[];ok=[]
    for i in range(len(MM)):
        q=MM[i][::2,::2]>128; rs=q[:,90:390].sum(1); y=np.nonzero(rs>12)[0]
        if not len(y) or y[0]>130: continue
        z=q[y[0]:y[0]+36]; xs=np.nonzero(z)[1]; ok.append(i); o.append((xs.mean()*4,y[0]*4+190))
    o=np.array(o); g=np.stack([np.interp(np.arange(len(MM)),ok,o[:,k]) for k in (0,1)],1); np.save('glowy.npy',g); print(len(ok),np.percentile(o,[0,1,50,99,100],axis=0)); sys.exit()
_g=np.load('glowy.npy') if os.path.exists('glowy.npy') else np.tile([1000.,330.],(26760,1))
_k=np.exp(-.5*(np.arange(-90,91)/32.)**2); _k/=_k.sum(); GS=np.stack([np.convolve(np.pad(_g[:,i],90,mode='edge'),_k,'valid') for i in (0,1)],1)
LOGO=cv2.imread(SY+'intro.png')[380:705,160:475].copy()     # okrag z logo
def nak(im,draw):
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(q); draw(c); b=R.buf(q); return cv2.add(cv2.multiply(im,255-cv2.merge([b[:,:,3]]*3),scale=1/255),b[:,:,:3].copy())
def poswiata(im,draw,g=26,k=.5):
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(q); draw(c); b=R.buf(q); rgb=b[:,:,:3].copy(); im=cv2.add(im,cv2.convertScaleAbs(R.blur(rgb,g),alpha=k)); return cv2.add(cv2.multiply(im,255-cv2.merge([b[:,:,3]]*3),scale=1/255),rgb)
def pop(u,a): z=cl((u-a)/.34); return 0 if z<=0 else 1+ (1-z)**3*.22
def deptekst(u,d,L):
    out=1-ss(u,d-.28,d)
    def f(c):
        for a,s,sz,col,X,Y,al in L:
            p=pop(u,a)
            if not p: continue
            e=min(1,(u-a)/.14)*out; sz=min(sz,365) if al==0 and set(s)&set('ŚĆŃÓŹ') else sz; X=X+44 if al<0 else X-44 if al>0 else X; font(c,"Anton",sz); ww=tw(c,s,1); k=min(1,(1790 if al==0 else 650)/ww); ww*=k; cx=X if al==0 else X+ww/2 if al<0 else X-ww/2
            c.save(); z=p*(1+.012*(u-a)); c.translate(cx,Y-sz*.36); c.scale(z,z); c.translate(-cx,-(Y-sz*.36)); tx(c,s,X,Y,sz*k,col,e,al,mx=1790); c.restore()
    return f
def paneltekst(u,d,L,kol):
    AD=[l[4] for l in L]; AD=[]
    for p1,p2 in zip(L,L[1:]):
        m1,m2=p1[1][0]=="~",p2[1][0]=="~"; AD.append(max(p2[2]*(.90 if not m2 else .80)+(34 if not m1 and not m2 else 26 if m1 and m2 else 30 if m2 else 50), 0))
    AD.append(0); top=L[0][2]*.86; hh=top+sum(AD); y=H/2-hh/2+top
    def f(c):
        y_=y; k=eo(u,.1,.6)*(1-ss(u,d-.4,d)); c.rectangle(110,H/2-hh/2-26,10,(hh+62)*k); c.set_source_rgba(*kol,k); c.fill()
        for (a,s,sz,col,_),od in zip(L,AD):
            e=eo(u,a,a+.28)*(1-ss(u,d-.36,d-.04)); S_=s.startswith("~"); tx(c,s.lstrip("~"),165-(1-e)*60,y_,sz,col,e,-1,mx=815,fo="Source Sans 3" if S_ else "Anton",b=S_,sp=0 if S_ else 1); y_+=od
    return f
def dymek(u,d,WS,sub):
    e=eo(u,-.3,.15)*(1-ss(u,d-.3,d)); 
    def f(c):
        font(c,"Source Sans 3",76,True); x0,y0,ww=110,0,760; L=[[]]; x=0; sp=c.text_extents(" ")[4]+4
        for a,s in WS:
            l=tw(c,s)
            if x+l>ww-110: L.append([]); x=0
            L[-1].append((a,s,x)); x+=l+sp
        hh=150+len(L)*96+40; y0=H/2-hh/2; rr(c,x0,y0,ww,hh,34); c.set_source_rgba(.10,.095,.09,.96*e); c.fill_preserve(); c.set_source_rgba(*GL,.85*e); c.set_line_width(5); c.stroke()
        c.move_to(x0+ww-2,y0+hh*.52-30); c.line_to(x0+ww+52,y0+hh*.52+6); c.line_to(x0+ww-2,y0+hh*.52+30); c.close_path(); c.set_source_rgba(*GL,.85*e); c.fill()
        c.arc(x0+82,y0+80,34,0,7); c.set_source_rgba(*MUT,.55*e); c.fill(); c.arc(x0+82,y0+70,12,0,7); c.set_source_rgba(.1,.1,.1,e); c.fill(); c.arc(x0+82,y0+103,21,pi,2*pi); c.fill(); tx(c,sub,x0+138,y0+94,42,MUT,e,-1,fo="Source Sans 3",b=True,sp=0)
        last=max([a for a,_ in WS if a<=u] or [0]); 
        for i,l in enumerate(L):
            for a,s,x in l:
                q=eo(u,a,a+.14)*e
                if q>0: tx(c,s,x0+54+x,y0+205+i*96+(1-q)*14,76,GL if a==last and u-a<.5 else TXT,q,-1,fo="Source Sans 3",b=True,sp=0)
    return f
# ---------------- plansza tytulowa
MF=None
def wyc(t,z,X,Y,W_=W):
    Q=Wej(t); f,a=Q.get(t); a=czysc(f,a); f=bal(f,t); Q.v.p.kill(); mk0=a.copy(); cx,cy=GS[round(t*F)]
    M=np.float32([[z,0,X-cx*z],[0,z,Y-cy*z]]); im=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC); M2=np.float32([[2*z,0,X-cx*z],[0,2*z,Y-cy*z]]); a=cv2.warpAffine(a,M2,(W,H),flags=cv2.INTER_CUBIC); a=cv2.GaussianBlur(a,(0,0),1.5); a=np.clip((a.astype(np.float32)-60)*1.32,0,255).astype(np.uint8)
    im=KK.grade(im); im=cv2.addWeighted(im,1.25,cv2.GaussianBlur(im,(0,0),2.2),-.25,0); return im,a
TK=104.3
def logo(im,cx,cy,r,al=1.):
    k=r*2/LOGO.shape[1]*1.2; l=cv2.resize(LOGO,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h,w_=l.shape[:2]; mm=np.zeros((h,w_),np.uint8); cv2.circle(mm,(w_//2,h//2),r,int(255*al),-1,cv2.LINE_AA); y0,x0=cy-h//2,cx-w_//2; m3=cv2.merge([mm]*3); roi=im[y0:y0+h,x0:x0+w_]; im[y0:y0+h,x0:x0+w_]=cv2.add(cv2.multiply(l,m3,scale=1/255),cv2.multiply(roi,255-m3,scale=1/255)); return im
def karta(u):
    global MF
    if MF is None: MF=wyc(TK,1.42,1400,470)
    im=cv2.add(sc2.BASE,R.radial(1420,520,1150,(.36,.23,.06)))
    def zeg(c):
        for g in range(6):
            x0=1010+g*152; y0=150+((g*37)%23)
            for k in range(5):
                z=cl((u-.05-.045*(g*5+k))/.16); 
                if z<=0: continue
                P(c,GL,.62,11)
                if k<4: c.move_to(x0+k*27,y0+3*k%5); c.line_to(x0+k*27+4,y0+190*z)
                else: c.move_to(x0-18,y0+150); c.line_to(x0-18+126*z,y0+150-118*z)
                c.stroke()
    im=poswiata(im,zeg,22,.25); p=eo(u,.0,.55); f,a=MF; z=1+.012*u; M=np.float32([[z,0,1420*(1-z)+(1-p)*160],[0,z,470*(1-z)]]); f=cv2.warpAffine(f,M,(W,H)); a=cv2.warpAffine(a,M,(W,H)); a=cv2.convertScaleAbs(a,alpha=p)
    A=cv2.merge([a]*3); im=cv2.add(cv2.multiply(f,A,scale=1/255),cv2.multiply(im,255-A,scale=1/255))
    def t(c):
        for s,x,y,sz,col,a_ in (("30 DNI",110,500,310,TXT,.12),("TO PUŁAPKA?",110,780,270,GL,.34)):
            q=eo(u,a_,a_+.4)
            if q>0: c.save(); c.rectangle(0,y-sz*1.12,W,sz*1.24); c.clip(); tx(c,s,x,y+(1-q)*sz,sz,col,1,-1,mx=1000); c.restore()
        c.rectangle(110,850,430*eo(u,.6,1.0),9); c.set_source_rgba(*GL,1); c.fill(); tx(c,"i co zrobić trzydziestego pierwszego dnia",110,918,46,TXT,eo(u,.8,1.1),-1,mx=850,fo="Source Sans 3",b=True,sp=0)
        tx(c,"KTO TY JESTEŚ?",215,150,54,TXT,eo(u,.3,.6),-1); tx(c,"Marek Środziński · podcast",216,196,32,MUT,eo(u,.4,.7),-1,fo="Source Sans 3",b=True,sp=0)
    im=poswiata(im,t,24,.28); im=logo(im,155,155,46,eo(u,.2,.5)); im=nak(im,lambda c:(c.new_path(),c.arc(155,155,48,-pi/2,-pi/2+2*pi*eo(u,.1,.7)),c.set_source_rgba(*GL,1),c.set_line_width(4),c.stroke())); al=min(1,u/.12+.2,(INTRO-u)/.25); return cv2.convertScaleAbs(im,alpha=al)
# ---------------- plansza koncowa: okna na filmy (1060,150,740x416) i (1060,640,500x281), subskrypcja (1690,780)
def okienka(c,u,ub):
    p=eo(u,0,.45); q=eo(ub,0,.45); pu=.75+.25*sin(u*4)
    if p>0: rr(c,1052,142,756*p,432,20); c.set_source_rgba(.09,.085,.08,.95*p); c.fill_preserve(); c.set_source_rgba(*GL,pu*p); c.set_line_width(8); c.stroke(); tx(c,"OBEJRZYJ TERAZ",1056,112,58,GL,p,-1); tx(c,"JAK PRZESTAĆ CHCIEĆ PIĆ",1430,375,62,MUT,p*.8,mx=680)
    if q>0:
        rr(c,1052,650,516,297,18); c.set_source_rgba(.09,.085,.08,.95*q); c.fill_preserve(); c.set_source_rgba(*MUT,.7*q); c.set_line_width(5); c.stroke(); tx(c,"POTEM TEN",1056,628,40,TXT,q,-1)
        c.new_path(); c.arc(1690,790,104,0,7); c.set_source_rgba(.09,.085,.08,q); c.fill_preserve(); c.set_source_rgba(*GL,q); c.set_line_width(6); c.stroke(); tx(c,"SUBSKRYBUJ",1690,960,44,TXT,q)
def outro(u):
    im=cv2.add(sc2.BASE,R.radial(480,540,1000,(.22,.15,.05)))
    def t(c):
        c.rectangle(0,0,W*eo(u,0,.7),9); c.set_source_rgba(*GL,1); c.fill(); okienka(c,9+u,u-.3)
        q=lambda i:eo(u,.15+i*.12,.5+i*.12)
        tx(c,"DZIĘKUJĘ, ŻE JESTEŚ.",110,235,118,TXT,q(0),-1,mx=860); c.rectangle(110,285,240*q(1),9); c.set_source_rgba(*GL,1); c.fill()
        for i,(a,b,col) in enumerate((("Bezpłatna rozmowa, 15 minut","ktotyjestes.eu/zapisy",GL),("Przewodnik dla bliskich","ktotyjestes.eu",GL),("W kryzysie dzwoń","116 123   ·   112",TXT))):
            y=400+i*165; tx(c,a,110,y,42,MUT,q(2+i),-1,fo="Source Sans 3",b=True,sp=0); tx(c,b,110,y+66,66,col,q(2+i),-1,fo="Source Sans 3",b=True,sp=0,mx=860)
        tx(c,"KTO TY JESTEŚ?",245,965,62,TXT,q(5),-1)
    im=poswiata(im,t,22,.22); im=logo(im,165,942,56,eo(u,.6,1.)); im=nak(im,lambda c:(c.new_path(),c.arc(165,942,59,-pi/2,-pi/2+2*pi*eo(u,.5,1.1)),c.set_source_rgba(*GL,1),c.set_line_width(5),c.stroke())); return cv2.convertScaleAbs(im,alpha=min(1,(OUTRO-u)/.8))
# ---------------- klatka
def klatka(i,Z):
    t=i/F
    if t>=KONIEC: return outro(t-KONIEC)
    if TI<=t<TI+INTRO: return karta(t-TI)
    full=None; al=0
    for x in S:
        if x[0]=='s' and x[1]<=t<x[2]:
            u=t-x[1]; d=x[2]-x[1]; al=min(1,(u+.04)/.2,(d-u)/.2); full=getattr(sc2,x[3])(u,d,x[4]); z=1+.05*(1-eo(u,0,.6))+.010*u/max(d,4)
            full=cv2.warpAffine(full,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
            if al>=1: return full
            break
    a,b,q=[s for s in SEG if s[2]<=t+1e-6][-1]; src=min(a+t-q,b-.04); f,mk=Z.get(src); mk=czysc(f,mk); f=bal(f,src); cx,cy=GS[min(round(src*F),len(GS)-1)]
    k,ut=uj(t); s0=(1.04 if k=='M' else 1.24)*(1+.004*min(ut,16)); px,py=960.,(400. if k=='M' else 425.); ciem=0.; dep=None; mood=0.; glow='C'; G_=None
    for x in S:
        if not(x[1]<=t<x[2]): continue
        u=t-x[1]; d=x[2]-x[1]
        if x[0] in 'pc':
            e=ss(u,0,.42) if u<d/2 else 1-ss(u,d-.42,d); e=max(e,1 if x[0]=='c' and x[1]<.1 and u<d/2 else 0); s0=lerp(s0,1.10,e); px=lerp(px,1410,e); py=lerp(py,420,e); ciem=e; dep=paneltekst(u,d,x[3],x[4]) if x[0]=='p' else dymek(u,d,x[3],x[4]); G_=e
        if x[0]=='d':
            e=ss(u,0,.22) if u<d/2 else 1-ss(u,d-.25,d); dwa=len(set(l[5] for l in x[3]))>1; s0=lerp(s0,1.0,e); py=lerp(py,560,e); ciem=.55*e; dep=deptekst(u,d,x[3])
        if x[0]=='e':
            e=ss(u,0,.6); s0=lerp(s0,1.10,e); px=lerp(px,520,e); py=lerp(py,420,e); ciem=e; dep=lambda c,u=u:okienka(c,u-.35,-1); G_=-e
    if G_: g=(abs(G_),'R' if G_>0 else 'L')
    else: g='C'
    D=(lambda im:poswiata(im,dep,28,.30)) if dep else None
    # GS srednio 70% sledzenia
    im=KK.komp(f,mk,s0,cx,cy,px,py,glow=g,ciem=ciem,dep=D,mood=mood)
    for x in S:
        if x[1]<=t<x[2]:
            if x[0]=='b': im=pasek(im,t-x[1],x[2]-x[1],x[3],x[4])
            if x[0]=='k': im=klik(im,t-x[1],x[2]-x[1])
    if full is not None: im=cv2.addWeighted(full,al,im,1-al,0)
    if TI+INTRO<=t<TI+INTRO+.25: im=cv2.convertScaleAbs(im,alpha=(t-TI-INTRO)/.25)
    return im
if __name__=='__main__':
    if sys.argv[1]=='klatki':
        Z=Wej(0); o=[]
        for t in map(float,sys.argv[3:]): o.append(cv2.resize(klatka(int(t*F),Z),(640,360),interpolation=cv2.INTER_AREA)); cv2.putText(o[-1],f"{t:.1f}",(570,350),0,.6,(0,255,255),2)
        while len(o)%3: o.append(o[-1]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)]))
    if sys.argv[1]=='czesc':
        k,a,b=map(int,sys.argv[2:5]); t0=time.time(); Z=Wej(max([s[0]+a/F-s[2] for s in SEG if s[2]<=a/F][-1],0))
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-profile:v','high','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'cz{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):
            p.stdin.write(klatka(i,Z).tobytes())
            if i%250==0: print(k,i-a,b-a,round(time.time()-t0),flush=True)
        p.stdin.close(); p.wait(); print(k,'KONIEC',flush=True)
    os._exit(0)
