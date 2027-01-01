"""Miniatura v3: duza twarz, naturalne swiatlo, bez poswiaty i bez tarczy. python3 mini3.py T A|B"""
import sys
from sc2 import *; import kam as KK, onnxruntime as o, random
T=float(sys.argv[1]); VAR=sys.argv[2]
import subprocess
S=o.InferenceSession('rvm.onnx'); r=[np.zeros((1,1,1,1),np.float32)]*4
p_=subprocess.Popen(f'ffmpeg -v error -ss {T-.3} -i film.mov -frames:v 10 -vf crop=2880:1620:480:170 -f rawvideo -pix_fmt bgr24 -',shell=True,stdout=subprocess.PIPE)
for _ in range(10):
    f=np.frombuffer(p_.stdout.read(2880*1620*3),np.uint8).reshape(1620,2880,3); x=cv2.resize(f,(1920,1080),interpolation=cv2.INTER_AREA)[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255
    _,p,*r=S.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.4],np.float32)})
m=(p[0,0].clip(0,1)*255).astype(np.uint8); m=cv2.min(m,cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(23,23))),cv2.getStructuringElement(2,(13,13))))
from czysc import czysc
m_=cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA); mc=cv2.resize(czysc(f,m_),(1920,1080),interpolation=cv2.INTER_CUBIC); m=cv2.min(m,mc)
q=m[:600,300:1700]; ys=np.nonzero((q>128).sum(1)>24)[0][0]; cx=np.nonzero(q[ys:ys+90]>128)[1].mean()+300; print('czubek',ys,cx)
z=1.50; X,TOP=1425,60; M=np.float32([[z/1.5,0,X-cx*z],[0,z/1.5,TOP-ys*z]])
A=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); Q=cv2.warpAffine(m,np.float32([[z,0,X-cx*z],[0,z,TOP-ys*z]]),(W,H),flags=cv2.INTER_CUBIC); Q=cv2.GaussianBlur(Q,(0,0),1.3); Q=np.clip((Q.astype(np.float32)-60)*1.36,0,255).astype(np.uint8)
A=(A.astype(np.float32)/255)**1.16*float(sys.argv[3] if len(sys.argv)>3 else 1.05); Y=A@np.float32([.114,.587,.299]); A=Y[...,None]+(A-Y[...,None])*.98; A*=np.float32([.97,1.0,1.0]); A=(A.clip(0,1)*255).astype(np.uint8); A=cv2.addWeighted(A,1.35,cv2.GaussianBlur(A,(0,0),2.0),-.35,0)
g_=np.random.default_rng(1).normal(0,3.2,(H,W,1)).astype(np.float32); A=(A.astype(np.float32)+g_).clip(0,255).astype(np.uint8)
# sciana: ciepla plama swiatla z prawej, faktura tynku, ciemno z lewej
rng=np.random.default_rng(4); n=sum(cv2.resize(rng.normal(0,1,(H//k,W//k)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for k,a in ((3,.25),(14,.4),(60,.6),(200,.8)))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); L=.10+.90*np.exp(-(((xx-1230)/640)**2+((yy-330)/620)**2)); L*=1+.11*n
bg=np.dstack([14*L+6,58*L+7,104*L+8]).clip(0,255)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); rnd=random.Random(7); Y_=(1,.77,0)
if VAR=='A':   # kreski odliczajace dni, wydrapane na scianie
    c.set_line_cap(cairo.LINE_CAP_ROUND); n_=0
    for row in range(5):
        for k in range(7):
            n_+=1; w=172; x0=845+k*w; y0=28+row*182; z_=n_ in(7,14,21,28)
            if n_>30: break
            P(c,(1,.80,.34),.55,5); c.rectangle(x0,y0,w-10,172); c.stroke()
            tx(c,str(n_),x0+(w-10)/2,y0+124,104,(1,.82,.42),.9,mx=130)
            P(c,(.98,.22,.12),.95,13); a_=rnd.uniform(-8,8); c.move_to(x0+22,y0+26+a_); c.line_to(x0+142,y0+146); c.stroke(); c.move_to(x0+140+a_,y0+24); c.line_to(x0+24,y0+148); c.stroke()
b=R.buf(s).copy().astype(np.float32); 
if VAR=='A':
    al=cv2.GaussianBlur(b[...,3],(0,0),1.6)/255*np.clip(1-.16*np.abs(n),.35,1)*np.clip((xx-1015)/40,0,1)*(.35+.6*L); bg=bg*(1-al[...,None])+b[...,:3]/np.maximum(b[...,3:],1)*255*al[...,None]*.95
sh=cv2.GaussianBlur(cv2.warpAffine(Q,np.float32([[1,0,46],[0,1,30]]),(W,H)),(0,0),34).astype(np.float32)/255; bg=bg*(1-.62*sh[...,None])
q=Q.astype(np.float32)[...,None]/255
# kontra: delikatne cieple swiatlo tylko na prawej krawedzi ciala (bez obrysu)
e=np.clip(q[...,0]-cv2.GaussianBlur(cv2.warpAffine(Q,np.float32([[1,0,-15],[0,1,5]]),(W,H)),(0,0),7).astype(np.float32)/255,0,1); Af=A.astype(np.float32); Af=Af+ (Af*.9+18)*e[...,None]*np.float32([.25,.62,1.0])*.9
im=(bg*(1-q)+Af*q); im*=(1-.55*np.clip((yy-800)/330,0,1)**1.4)[...,None]; im=im.clip(0,255).astype(np.uint8)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
top=70 if VAR=='A' else 52
rr(c,80,top,470,88,14); c.set_source_rgba(*Y_,1); c.fill(); tx(c,"BEZ ALKOHOLU",315,top+63,58,(.04,.04,.04),1,sp=4,mx=440)
if VAR=='A': tx(c,"30 DNI",74,535,400,TXT,1,-1,mx=915); tx(c,"I CO DALEJ?",74,850,300,Y_,1,-1,mx=915); tx(c,"KTO TY JESTEŚ",228,1020,58,TXT,1,-1); font(c,"Anton",58); tx(c,"?",228+tw(c,"KTO TY JESTEŚ",1)+2,1020,58,Y_,1,-1)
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
