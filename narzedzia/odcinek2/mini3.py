"""Miniatura v3: duza twarz, naturalne swiatlo, bez poswiaty i bez tarczy. python3 mini3.py T A|B"""
import sys
from sc2 import *; import kam as KK, onnxruntime as o, random
T=float(sys.argv[1]); VAR=sys.argv[2]
S=o.InferenceSession('rvm.onnx'); c=cv2.VideoCapture('film.mp4'); c.set(0,T*1000-200); r=[np.zeros((1,1,1,1),np.float32)]*4
for _ in range(11):
    ok,f=c.read(); f=cv2.resize(f,(1920,1080)); x=f[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255
    _,p,*r=S.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.4],np.float32)})
m=(p[0,0].clip(0,1)*255).astype(np.uint8); m=cv2.min(m,cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(23,23))),cv2.getStructuringElement(2,(13,13))))
f=cv2.fastNlMeansDenoisingColored(f,None,1.2,4,5,15)
q=m[:480,300:1500]; ys=np.nonzero((q>128).sum(1)>24)[0][0]; cx=np.nonzero(q[ys:ys+90]>128)[1].mean()+300; print('czubek',ys,cx)
z=1.93; X,TOP=1420,42; M=np.float32([[z,0,X-cx*z],[0,z,TOP-ys*z]])
from svet import Svet; sv=Svet(); SW=sv(f,cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA))
A=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); Q=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_CUBIC); Q=cv2.GaussianBlur(Q,(0,0),1.4); Q=np.clip((Q.astype(np.float32)-70)*1.42,0,255).astype(np.uint8)
SWb=cv2.GaussianBlur(SW,(0,0),7); SWb=SWb/ np.percentile(SWb.mean(2)[60:200,150:330],70); SWb=np.clip(SWb,.25,1.12)**.8
A=A.astype(np.float32)/255; Lm=cv2.warpAffine(SWb,np.float32([[4*z,0,X-cx*z],[0,4*z,TOP-ys*z]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
A=A**1.22*Lm*float(sys.argv[3] if len(sys.argv)>3 else 1.0)
Y=A@np.float32([.114,.587,.299]); k=.62; Yn=np.where(Y>k,k+(1-k)*.62*np.tanh((Y-k)/((1-k)*.62)),Y); A*=(Yn/np.maximum(Y,1e-3))[...,None]   # miekkie swiatla, bez przepalen
Y=A@np.float32([.114,.587,.299]); A=Y[...,None]+(A-Y[...,None])*1.10; A*=np.float32([.90,1.0,1.06])
A=(A.clip(0,1)*255).astype(np.uint8); A=cv2.addWeighted(A,1.45,cv2.GaussianBlur(A,(0,0),1.8),-.45,0); mk=np.zeros((H,W),np.float32); cv2.ellipse(mk,(1560,190),(105,95),20,0,360,1,-1); mk=cv2.GaussianBlur(mk,(0,0),28)[...,None]; A=(A*(1-mk)+cv2.GaussianBlur(A,(0,0),17)*mk).astype(np.uint8)   # plamy po przepaleniu na czole
bd=np.zeros((H,W),np.float32); cv2.ellipse(bd,(1440,680),(260,230),0,0,360,1,-1); bd=cv2.GaussianBlur(bd,(0,0),30)*(cv2.GaussianBlur(cv2.cvtColor(A,6),(0,0),6)<120); bd=cv2.GaussianBlur(bd,(0,0),8)[...,None]*.75; A=(A*(1-bd)+cv2.cvtColor(A,6)[...,None]*np.float32([.95,.99,1.05])*bd).clip(0,255).astype(np.uint8)
g_=np.random.default_rng(1).normal(0,3.2,(H,W,1)).astype(np.float32); A=(A.astype(np.float32)+g_).clip(0,255).astype(np.uint8)
# sciana: ciepla plama swiatla z prawej, faktura tynku, ciemno z lewej
rng=np.random.default_rng(4); n=sum(cv2.resize(rng.normal(0,1,(H//k,W//k)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for k,a in ((3,.25),(14,.4),(60,.6),(200,.8)))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); L=.10+.90*np.exp(-(((xx-1230)/640)**2+((yy-330)/620)**2)); L*=1+.11*n
bg=np.dstack([14*L+6,58*L+7,104*L+8]).clip(0,255)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); rnd=random.Random(7); Y_=(1,.77,0)
if VAR=='A':   # kreski odliczajace dni, wydrapane na scianie
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for row in range(5):
        for k in range(12):
            x0=690+k*205+rnd.uniform(-14,14)+(row%2)*70; y0=70+row*200+rnd.uniform(-12,12)
            for i in range(5):
                P(c,(1,.80,.30),rnd.uniform(.75,1),rnd.uniform(8,11))
                if i<4: x=x0+i*31+rnd.uniform(-4,4); c.move_to(x+rnd.uniform(-5,5),y0+rnd.uniform(-8,8)); c.line_to(x+rnd.uniform(-7,7),y0+126+rnd.uniform(-10,10))
                else: c.move_to(x0-26,y0+100); c.line_to(x0+122,y0+26)
                c.stroke()
b=R.buf(s).copy().astype(np.float32); 
if VAR=='A':
    al=cv2.GaussianBlur(b[...,3],(0,0),1.6)/255*np.clip(1-.16*np.abs(n),.35,1)*np.clip((xx-1030)/70,0,1)*(.25+.75*L); bg=bg*(1-al[...,None])+np.float32([70,180,238])*al[...,None]
sh=cv2.GaussianBlur(cv2.warpAffine(Q,np.float32([[1,0,46],[0,1,30]]),(W,H)),(0,0),34).astype(np.float32)/255; bg=bg*(1-.62*sh[...,None])
q=Q.astype(np.float32)[...,None]/255
# kontra: delikatne cieple swiatlo tylko na prawej krawedzi ciala (bez obrysu)
e=np.clip(q[...,0]-cv2.GaussianBlur(cv2.warpAffine(Q,np.float32([[1,0,-15],[0,1,5]]),(W,H)),(0,0),7).astype(np.float32)/255,0,1); Af=A.astype(np.float32); Af=Af+ (Af*.9+18)*e[...,None]*np.float32([.25,.62,1.0])*.9
im=(bg*(1-q)+Af*q); im*=(1-.55*np.clip((yy-800)/330,0,1)**1.4)[...,None]; im=im.clip(0,255).astype(np.uint8)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
top=70 if VAR=='A' else 52
rr(c,80,top,590,88,14); c.set_source_rgba(*Y_,1); c.fill(); tx(c,"BENZODIAZEPINY",375,top+63,58,(.04,.04,.04),1,sp=4,mx=550)
if VAR=='A': tx(c,"KIEDY TO",74,500,330,TXT,1,-1,mx=980); tx(c,"MINIE?",74,893,404,Y_,1,-1,mx=990); tx(c,"KTO TY JESTEŚ",228,1020,58,TXT,1,-1); font(c,"Anton",58); tx(c,"?",228+tw(c,"KTO TY JESTEŚ",1)+2,1020,58,Y_,1,-1)
else:
    tx(c,"KIEDY TO",74,440,300,TXT,1,-1,mx=940); tx(c,"MINIE?",74,800,370,Y_,1,-1,mx=930)
    for i in range(6):
        x=80+i*146; y=868; w=126
        rr(c,x,y,w,w,16); c.set_source_rgba(*((.95,.93,.88) if i<5 else Y_),1 if i<5 else 1); c.fill()
        if i<5:
            P(c,(.78,.10,.08),1,17); c.set_line_cap(cairo.LINE_CAP_ROUND); j=rnd.uniform(-5,5); c.move_to(x+26,y+28+j); c.line_to(x+100,y+98); c.stroke(); c.move_to(x+100+j,y+26); c.line_to(x+28,y+100); c.stroke()
        else: tx(c,"?",x+w/2,y+108,112,(.04,.04,.04),1)
b=R.buf(s); al=b[:,:,3].copy(); shd=cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,6],[0,1,10]]),(W,H)),(0,0),16)
im=cv2.multiply(im,255-cv2.convertScaleAbs(cv2.merge([shd]*3),alpha=.75),scale=1/255)
im=cv2.add(cv2.multiply(im,255-cv2.merge([al]*3),scale=1/255),b[:,:,:3].copy())
if VAR=='A':
    old=cv2.resize(cv2.imread('../sylwester/miniatura-sylwester.jpg'),(W,H),interpolation=cv2.INTER_CUBIC); lg=cv2.resize(old[965-93:965+93,167-93:167+93],(130,130),interpolation=cv2.INTER_AREA); mk=np.zeros((130,130),np.uint8); cv2.circle(mk,(65,65),64,255,-1,cv2.LINE_AA); mk=mk[...,None]/255.; x,y=76,932; im[y:y+130,x:x+130]=lg*mk+im[y:y+130,x:x+130]*(1-mk)
cv2.imwrite(f'mini3-{VAR}.png',im); cv2.imwrite(f'miniatura-{VAR}.jpg',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
