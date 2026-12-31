import sys
from sc2 import *; import kam as KK, onnxruntime as o
T=float(sys.argv[1]) if len(sys.argv)>1 else 726
S=o.InferenceSession('rvm.onnx'); c=cv2.VideoCapture('film.mp4'); c.set(0,T*1000-120); r=[np.zeros((1,1,1,1),np.float32)]*4
for _ in range(7):
    ok,f=c.read(); x=cv2.resize(f,(1920,1080))[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255
    _,p,*r=S.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.3],np.float32)})
m=(p[0,0].clip(0,1)*255).astype(np.uint8); m=cv2.min(m,cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(23,23))),cv2.getStructuringElement(2,(13,13)))); f=cv2.fastNlMeansDenoisingColored(f,None,3,3,5,15); cv2.imwrite('wyc.png',np.dstack([f,m]))
q=m[:480,300:1500]; ys=np.nonzero((q>128).sum(1)>24)[0][0]; cx=np.nonzero(q[ys:ys+70]>128)[1].mean()+300; cy=ys+150; z=2.12; X,Y=1425,470
M=np.float32([[z,0,X-cx*z],[0,z,Y-cy*z]]); A=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4); Q=cv2.GaussianBlur(cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_CUBIC),(0,0),1.6); Q=np.clip((Q.astype(np.float32)-60)*1.32,0,255).astype(np.uint8)
from svet import Svet; SW=Svet()(f,cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA)); A=cv2.LUT(A,KK.LF); A=cv2.multiply(A,cv2.warpAffine(SW,np.float32([[4*z,0,X-cx*z],[0,4*z,Y-cy*z]]),(W,H),borderMode=cv2.BORDER_REPLICATE),dtype=cv2.CV_8U); A=cv2.addWeighted(A,1.45,cv2.GaussianBlur(A,(0,0),3),-.45,0); A=cv2.convertScaleAbs(A,alpha=1.22,beta=4)
bg=cv2.add(cv2.add(BASE,R.radial(1420,520,1150,(.42,.26,.06))),0)
f_=R.Fr(bg)
def zeg(c):
    for i in range(60): an=i*pi/30; r0=480 if i%5 else 445; P(c,GL,.6,5 if i%5 else 10); c.move_to(X+r0*cos(an),540+r0*sin(an)); c.line_to(X+515*cos(an),540+515*sin(an)); c.stroke()
f_.add(zeg,26,.6); bg=f_.im
h=cv2.subtract(cv2.GaussianBlur(cv2.dilate(Q,cv2.getStructuringElement(2,(19,19))),(0,0),7),Q); bg=cv2.add(bg,(h[...,None]*np.array([.05,.66,.92])).clip(0,255).astype(np.uint8)); q=cv2.merge([Q]*3); im=cv2.add(cv2.multiply(bg,255-q,scale=1/255),cv2.multiply(A,q,scale=1/255))
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); Y_=(1,.77,0)
rr(c,85,78,600,86,14); c.set_source_rgba(*Y_,1); c.fill(); tx(c,"BENZODIAZEPINY",385,139,56,(.04,.04,.04),1,sp=4,mx=560)
tx(c,"KIEDY TO",80,480,310,TXT,1,-1,mx=1000); tx(c,"MINIE?",80,855,390,Y_,1,-1,mx=1000)
tx(c,"KTO TY JESTEŚ",290,1003,62,TXT,1,-1); font(c,"Anton",62); tx(c,"?",290+tw(c,"KTO TY JESTEŚ",1)+2,1003,62,Y_,1,-1)
b=R.buf(s); im=cv2.add(cv2.multiply(im,255-cv2.merge([b[:,:,3]]*3),scale=1/255),b[:,:,:3].copy())
old=cv2.resize(cv2.imread('../sylwester/miniatura-sylwester.jpg'),(W,H),interpolation=cv2.INTER_CUBIC); mm=np.zeros((H,W),np.uint8); cv2.circle(mm,(167,965),93,255,-1); im[mm>0]=old[mm>0]
cv2.imwrite(f'mini-{int(T)}.png',im); cv2.imwrite('miniatura.jpg',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA),[1,92])
