"""Kamera: tlo studyjne (przyciemnione, rozmyte), Marek ostry, warstwa napisow ZA nim."""
import cv2,numpy as np
W,H=1920,1080
K17=cv2.getStructuringElement(2,(19,19)); K9b=cv2.getStructuringElement(2,(9,9)); K9=cv2.getStructuringElement(2,(11,11)); K5=cv2.getStructuringElement(2,(7,7))
x=np.arange(256)/255.
def krz(p): a,b=zip(*p); return np.interp(x,a,b)
_c=krz([(0,0),(.10,.07),(.3,.30),(.6,.66),(.85,.90),(1,.985)])
LF=(np.stack([np.clip(_c*.97,0,1),_c,np.clip(_c*1.015,0,1)],1)*255).round().astype(np.uint8).reshape(256,1,3)
_b=krz([(0,0),(.2,.07),(.5,.185),(.8,.30),(1,.37)])
LB=(np.stack([np.clip(_b*.80,0,1),_b*.93,np.clip(_b*1.10,0,1)],1)*255).round().astype(np.uint8).reshape(256,1,3)
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32); xx*=2; yy*=2
def rad(cx,cy,r,col): m=np.clip(1-np.hypot(xx-cx,yy-cy)/r,0,1)**1.7; return cv2.resize((m[...,None]*np.array(col[::-1],np.float32)*255).astype(np.uint8),(W,H))
GLOW={k:rad(cx,430,900,(.34,.215,.05)) for k,cx in (('C',960),('R',1370),('L',560))}
VG=cv2.resize((np.clip(1.08-(((xx/W-.5)**2)*1.5+((yy/H-.45)**2)*1.3),.45,1)*255).astype(np.uint8),(W,H)); VG=cv2.merge([VG]*3)
def komp(f,m,s,cx,cy,px,py,glow='C',ciem=0.,dep=None,mood=0.):
    """f klatka, m maska 960x540, s zoom, (cx,cy) twarz w zrodle -> (px,py) w kadrze; ciem 0..1 gasi tlo; dep(im) rysuje za Markiem"""
    ox=px-cx*s; oy=py-cy*s; oy=max(oy,H-H*s)
    M=np.float32([[s,0,ox],[0,s,oy]]); im=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    o_=cv2.morphologyEx(m,cv2.MORPH_OPEN,K9); m=cv2.min(m,cv2.dilate(o_,K5)); yh=int(cy/2+62); h_=m[:yh+20]; o2=cv2.dilate(cv2.morphologyEx(h_,cv2.MORPH_OPEN,K17),K9b); m=m.copy(); m[:yh]=cv2.min(h_,o2)[:yh]
    a=cv2.warpAffine(m,np.float32([[2*s,0,ox],[0,2*s,oy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=cv2.GaussianBlur(a,(0,0),1.3); a=np.clip((a.astype(np.float32)-46)*1.24,0,255).astype(np.uint8)
    q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),3.2); bg=cv2.LUT(cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR),LB)
    if ciem>0: bg=cv2.convertScaleAbs(bg,alpha=1-ciem*.80)
    g=GLOW[glow] if isinstance(glow,str) else glow
    bg=cv2.add(cv2.multiply(bg,VG,scale=1/255),cv2.convertScaleAbs(g,alpha=.9-.45*mood))
    fg=cv2.LUT(im,LF)
    sh=cv2.GaussianBlur(cv2.resize(fg,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),1.4); fg=cv2.addWeighted(fg,1.14,cv2.resize(sh,(W,H)),-.14,0)
    if mood>0: gr=cv2.cvtColor(cv2.cvtColor(fg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); fg=cv2.addWeighted(fg,1-.6*mood,gr,.6*mood,0); bg=cv2.addWeighted(bg,1-.5*mood,cv2.cvtColor(cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35*mood,0)
    if dep is not None: bg=dep(bg)
    # delikatna zlota krawedz
    e=cv2.resize(cv2.subtract(a,cv2.warpAffine(a,np.float32([[1,0,0],[0,1,7]]),(W,H))),(W//4,H//4),interpolation=cv2.INTER_AREA); e=cv2.resize(cv2.GaussianBlur(e,(0,0),1.2),(W,H))
    fg=cv2.add(fg,cv2.merge([cv2.convertScaleAbs(e,alpha=.03),cv2.convertScaleAbs(e,alpha=.16),cv2.convertScaleAbs(e,alpha=.24)]))
    A=cv2.merge([a]*3); return cv2.add(cv2.multiply(fg,A,scale=1/255),cv2.multiply(bg,255-A,scale=1/255))
