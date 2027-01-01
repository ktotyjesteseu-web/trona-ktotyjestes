"""usuwa z maski: listwe przy czaszce i resztki zaglowka przy szyi"""
import cv2,numpy as np
E31=cv2.getStructuringElement(2,(61,61)); E5=cv2.getStructuringElement(2,(5,5)); E7=cv2.getStructuringElement(2,(7,7))
def czysc(f,m):
    m=m.copy(); q=m[::2,::2]>128; y=np.nonzero(q[:,90:390].sum(1)>12)[0]
    if not len(y): return m
    ys=y[0]*2; h=m[:min(ys+190,540)]
    hp=cv2.copyMakeBorder(h[::2,::2],40,0,0,0,cv2.BORDER_CONSTANT,value=0); o=cv2.morphologyEx(hp,cv2.MORPH_OPEN,E31)[40:]; o=cv2.dilate(cv2.resize(o,(h.shape[1],h.shape[0]),interpolation=cv2.INTER_LINEAR),np.ones((3,3),np.uint8))
    n=min(ys+84,h.shape[0]); w=np.clip((n-np.arange(h.shape[0]))/14.,0,1)[:,None]; h[:]=(np.minimum(h,o)*w+h*(1-w)).astype(np.uint8)
    # elipsa czaszki: odporne dopasowanie krawedzi, wszystko poza nia znika
    R_=np.arange(ys+3,min(ys+80,h.shape[0]),2); L=[];P_=[]
    for y_ in R_:
        x_=np.nonzero(h[y_]>128)[0]
        if len(x_)<20: continue
        L.append((x_[0],y_)); P_.append((x_[-1],y_))
    if len(L)<20: return m
    p=np.array(L+P_,np.float64); c0=p.mean(0); u=(p-c0)/80.; w=np.ones(len(p)); A=np.stack([u[:,0]**2,u[:,0]*u[:,1],u[:,1]**2,u[:,0],u[:,1]],1); k=None
    for _ in range(12):
        k=np.linalg.lstsq(A*w[:,None],w,rcond=None)[0]; g=A@k-1; gr=np.hypot(2*k[0]*u[:,0]+k[1]*u[:,1]+k[3],k[1]*u[:,0]+2*k[2]*u[:,1]+k[4]); d=g/np.maximum(gr,1e-6)*80*np.sign(k[0]); w=np.where(d>0,1/(1+(d/.8)**2),1/(1+(d/2.)**2))
    if k[1]**2-4*k[0]*k[2]>=0: return m
    yy,xx=np.mgrid[0:n,0:960]; X=(xx-c0[0])/80.; Y=(yy-c0[1])/80.; g=k[0]*X*X+k[1]*X*Y+k[2]*Y*Y+k[3]*X+k[4]*Y-1; gr=np.hypot(2*k[0]*X+k[1]*Y+k[3],k[1]*X+2*k[2]*Y+k[4]); d=g/np.maximum(gr,1e-6)*80*np.sign(k[0])
    q=np.clip(1.6-d,0,1)*255; ww=np.clip((ys+58-yy)/14.,0,1); m[:n]=np.minimum(m[:n],q*ww+255*(1-ww)).astype(np.uint8); return m
