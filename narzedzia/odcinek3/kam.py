"""Kamera: tlo studyjne (przyciemnione, rozmyte), Marek ostry, warstwa napisow ZA nim."""
import cv2,numpy as np
W,H=1920,1080
K17=cv2.getStructuringElement(2,(19,19)); K9b=cv2.getStructuringElement(2,(9,9)); K9=cv2.getStructuringElement(2,(11,11)); K5=cv2.getStructuringElement(2,(7,7))
x=np.arange(256)/255.
def krz(p): a,b=zip(*p); return np.interp(x,a,b)
_c=krz([(0,0),(.10,.06),(.3,.275),(.5,.50),(.7,.71),(.85,.84),(1,.93)])
LF=(np.stack([np.clip(_c*.92,0,1),_c*.98,np.clip(_c*1.03,0,1)],1)*255).round().astype(np.uint8).reshape(256,1,3)
_b=krz([(0,0),(.2,.07),(.5,.185),(.8,.30),(1,.37)])
LB=(np.stack([np.clip(_b*.80,0,1),_b*.93,np.clip(_b*1.10,0,1)],1)*255).round().astype(np.uint8).reshape(256,1,3)
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32); xx*=2; yy*=2
def rad(cx,cy,r,col): m=np.clip(1-np.hypot(xx-cx,yy-cy)/r,0,1)**1.7; return cv2.resize((m[...,None]*np.array(col[::-1],np.float32)*255).astype(np.uint8),(W,H))
GLOW={k:rad(cx,430,900,(.34,.215,.05)) for k,cx in (('C',960),('R',1370),('L',560))}
VG=cv2.resize((np.clip(1.08-(((xx/W-.5)**2)*1.5+((yy/H-.45)**2)*1.3),.45,1)*255).astype(np.uint8),(W,H)); VG=cv2.merge([VG]*3)
_n=cv2.resize(np.random.default_rng(3).normal(0,1,(18,32)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
def _bg(cx):
    X=cv2.resize(xx,(W,H)); Y=cv2.resize(yy,(W,H)); L=(.10+.62*np.exp(-(((X-cx)/640)**2+((Y-360)/540)**2)))*(1+.06*_n); return np.dstack([20*L+8,60*L+9,106*L+10]).clip(0,255).astype(np.uint8)
BGS={'C':_bg(1380),'R':_bg(1560),'L':_bg(420)}
DOL=(np.clip(1-.42*np.clip((np.arange(H)-820)/300,0,1),0,1)*255).astype(np.uint8); DOL=cv2.merge([np.repeat(DOL[:,None],W,1)]*3)
_g=x**1.10; GL_=(np.stack([np.clip(_g*1.0,0,1),_g*.985,np.clip(_g*.985,0,1)],1)*255).round().astype(np.uint8).reshape(256,1,3)
def grade(im):
    im=cv2.LUT(im,GL_); y=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); return cv2.addWeighted(im,.88,y,.12,0)
def komp(f,m,s,cx,cy,px,py,glow='C',ciem=0.,dep=None,mood=0.,sw=None):
    """f klatka, m maska 960x540, s zoom, (cx,cy) twarz w zrodle -> (px,py) w kadrze; ciem 0..1 gasi tlo; dep(im) rysuje za Markiem"""
    ox=px-cx*s; oy=py-cy*s; oy=max(oy,H-H*s)
    M=np.float32([[s,0,ox],[0,s,oy]]); im=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    o_=cv2.morphologyEx(m,cv2.MORPH_OPEN,K9); m=cv2.min(m,cv2.dilate(o_,K5)); yh=int(cy/2+62); h_=m[:yh+20]; o2=cv2.dilate(cv2.morphologyEx(h_,cv2.MORPH_OPEN,K17),K9b); m=m.copy(); m[:yh]=cv2.min(h_,o2)[:yh]
    a=cv2.warpAffine(m,np.float32([[2*s,0,ox],[0,2*s,oy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=cv2.GaussianBlur(a,(0,0),1.3); a=np.clip((a.astype(np.float32)-46)*1.24,0,255).astype(np.uint8)
    if isinstance(glow,str): bg=BGS[glow]
    else: w_,zn=glow; bg=cv2.addWeighted(BGS['C'],1-w_,BGS[zn],w_,0)
    if ciem>0: bg=cv2.convertScaleAbs(bg,alpha=1-ciem*.62)
    fg=cv2.multiply(grade(im),DOL,scale=1/255)
    if sw is not None:
        S=cv2.warpAffine(sw,np.float32([[4*s,0,ox],[0,4*s,oy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); fg=cv2.multiply(fg,S,dtype=cv2.CV_8U)
        y=cv2.cvtColor(cv2.cvtColor(fg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); fg=cv2.addWeighted(fg,1.10,y,-.10,0)
    sh=cv2.GaussianBlur(cv2.resize(fg,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),1.4); fg=cv2.addWeighted(fg,1.10,cv2.resize(sh,(W,H)),-.10,0)
    if mood>0: gr=cv2.cvtColor(cv2.cvtColor(fg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); fg=cv2.addWeighted(fg,1-.6*mood,gr,.6*mood,0); bg=cv2.addWeighted(bg,1-.5*mood,cv2.cvtColor(cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35*mood,0)
    if dep is not None: bg=dep(bg)
    # delikatna zlota krawedz
    e=cv2.resize(cv2.subtract(a,cv2.warpAffine(a,np.float32([[1,0,0],[0,1,7]]),(W,H))),(W//4,H//4),interpolation=cv2.INTER_AREA); e=cv2.resize(cv2.GaussianBlur(e,(0,0),1.2),(W,H))
    if sw is not None: e=cv2.convertScaleAbs(cv2.GaussianBlur(e,(0,0),4),alpha=.45)
    fg=cv2.add(fg,cv2.merge([cv2.convertScaleAbs(e,alpha=.03),cv2.convertScaleAbs(e,alpha=.10),cv2.convertScaleAbs(e,alpha=.16)]))
    if sw is not None:
        a4=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA); r1=cv2.subtract(a4,cv2.warpAffine(a4,np.float32([[1,0,-5*s/1.26],[0,1,2.2*s/1.26]]),(W//4,H//4),borderMode=cv2.BORDER_REPLICATE)); r1=cv2.GaussianBlur(r1,(0,0),1.5*s/1.26)
        r1=cv2.resize(r1,(W,H)).astype(np.float32)/255; y=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; r1=np.clip(r1*(.18+.95*y),0,1)*(1-.7*mood)
        fg=cv2.add(fg,cv2.merge([r1*56,r1*88,r1*112]).astype(np.uint8))
    A=cv2.merge([a]*3); return cv2.add(cv2.multiply(fg,A,scale=1/255),cv2.multiply(bg,255-A,scale=1/255))
