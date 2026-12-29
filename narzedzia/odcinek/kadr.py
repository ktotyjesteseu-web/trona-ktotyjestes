import cv2,numpy as np
W,H=1920,1080
KAD={'M':(875,500,1.30,.485,.31),'B':(875,520,1.58,.485,.335)}   # twarz x,y w zrodle; zoom; polozenie twarzy w kadrze
x=np.arange(256)/255.
def krz(p): xs,ys=zip(*p); return np.interp(x,xs,ys)
_c=krz([(0,0),(.12,.10),(.3,.29),(.6,.60),(.85,.84),(1,.965)])
LUT=np.stack([np.clip(_c*.955+.004,0,1),np.clip(_c*.992,0,1),np.clip(_c*1.012,0,1)],1); LUT=(LUT*255).round().astype(np.uint8).reshape(256,1,3)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx/W-.485)*1.0,(yy/H-.42)*.8); VG=np.clip(1.03-np.clip(d-.25,0,1)**1.5*1.25,.42,1); VG=np.minimum(VG,1)
VG=(VG*255).astype(np.uint8)[...,None].repeat(3,2)
def kadr(f,k,z=1.,dx=0,sharp=False):
    fx,fy,s,px,py=KAD[k]; s*=z; X,Y=px*W,py*H; ox=X-fx*s+dx; oy=Y-fy*s
    oy=max(min(oy,0),H-H*s); ox=ox
    im=cv2.warpAffine(f,np.float32([[s,0,ox],[0,s,oy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if sharp: im=cv2.addWeighted(im,1.18,cv2.GaussianBlur(im,(0,0),2.0),-.18,0)
    return cv2.multiply(cv2.LUT(im,LUT),VG,scale=1/255)
if __name__=='__main__':
    a=cv2.imread('s1.png'); b=cv2.imread('s2.png'); o=[kadr(a,'M'),kadr(b,'B')]
    from sc import panel,TXT,GL,RED
    o+=[panel(kadr(a,'M',dx=0),3,6,[(.3,"NIGDY NAGLE",130,RED,150),(1,"DRGAWKI → 112",90,GL,110)],kol=RED),panel(kadr(b,'B'),3,6,[(.3,"NIGDY NAGLE",130,RED,150)],kol=RED)]
    cv2.imwrite('k.jpg',np.vstack([np.hstack([cv2.resize(q,(960,540),interpolation=cv2.INTER_AREA) for q in o[i:i+2]]) for i in (0,2)]))
