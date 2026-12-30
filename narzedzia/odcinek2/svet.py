"""Swiatlo studyjne w postprodukcji: siatka twarzy + elipsoida glowy + bryla ciala -> swiatlo glowne z lewej, miekki cien, kontra z tylu."""
import cv2,numpy as np
from ai_edge_litert.interpreter import Interpreter
def nrm(v): v=np.array(v,np.float32); return v/np.linalg.norm(v)
KEY=nrm((-.66,-.40,.66)); FILL=nrm((.55,-.05,.83))
KK_=np.array((.95,.99,1.03),np.float32); KF=np.array((1.03,1.0,.98),np.float32)   # BGR: klucz cieply, wypelnienie chlodne
class Svet:
    def __init__(s,klucz=1.02,wyp=.20,amb=.13):
        s.it=Interpreter('/home/claude/benzo2/face_landmark.tflite',num_threads=1); s.it.allocate_tensors(); s.i=s.it.get_input_details()[0]['index']; s.o=s.it.get_output_details(); s.lm=None; s.tri=None; s.k=(klucz,wyp,amb); s.miss=0; s.top=None; s.pS=None
    def siatka(s,f,cx,cy,r):
        x0,y0=cx-r,cy-r; M=np.float32([[192/(2*r),0,-x0*192/(2*r)],[0,192/(2*r),-y0*192/(2*r)]])
        c=cv2.warpAffine(f,M,(192,192),flags=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255; s.it.set_tensor(s.i,c[None]); s.it.invoke(); L=None;sc=0
        for d in s.o:
            v=s.it.get_tensor(d['index'])
            if v.size==1404: L=v.reshape(468,3)
            elif v.size==1: sc=float(v.ravel()[0])
        k=2*r/192; return L*k+np.float32([x0,y0,0]),sc
    def wyg(s,L):
        c=L[:,:2].mean(0)
        if s.lm is None or np.abs(c-s.c).max()>22: s.c=c; s.sh=L-np.float32([*c,0]); s.top=None
        else: d=np.abs(c-s.c).max(); q=np.clip(.25+d/9,.25,.85); s.c=s.c*(1-q)+c*q; S_=L-np.float32([*c,0]); w=np.clip(.12+np.abs(S_-s.sh)[:,:2].mean()/14,.12,.6); s.sh=s.sh*(1-w)+S_*w
        return s.sh+np.float32([*s.c,0])
    def __call__(s,f,m):
        """f 1080p BGR, m maska 960x540 -> mapa mnoznika float32 270x480x3 (cwierc rozdzielczosci) i mapa kontry"""
        q=m[::2,::2]>128; y=np.nonzero(q[:,90:390].sum(1)>12)[0]
        if not len(y): return None
        top=y[0]*4; z=q[y[0]:y[0]+34]; hx=np.nonzero(z)[1].mean()*4
        c=s.lm
        if c is not None: a,b=c[:,:2].min(0),c[:,:2].max(0); cx,cy,r=(a[0]+b[0])/2,(a[1]+b[1])/2,max(b-a)*.75
        if c is None or abs(cx-hx)>70: cx,cy,r=hx,top+165,200
        L,sc=s.siatka(f,cx,cy,r)
        if sc<.5: L,sc=s.siatka(f,hx,top+165,200)
        if sc>=.5: s.miss=0; s.lm=s.wyg(L)
        else:
            s.miss+=1
            if s.lm is None: return None
        t_=top-s.c[1]; s.top=t_ if s.top is None else s.top*.85+t_*.15; top=s.top+s.c[1]
        L=s.lm; H_,W_=270,480; g=.25
        # cialo: pseudonormalne z rozmytej maski
        ms=cv2.resize(m,(W_,H_),interpolation=cv2.INTER_AREA).astype(np.float32)/255; h=cv2.GaussianBlur(ms,(0,0),20)+.6*cv2.GaussianBlur(ms,(0,0),8)
        gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)*7; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)*4; N=np.dstack([-gx,-gy,np.ones_like(gx)]); 
        # glowa: elipsoida (czubek z maski, broda i skronie z siatki)
        l_,r_=L[234],L[454]; ch=L[152]; hx_=(l_[0]+r_[0])/2; ry=(ch[1]+30-top)/2; cy_=top+ry; rx=max(60,abs(r_[0]-l_[0])/2*1.10); yaw=np.clip((L[1][0]-hx_)/rx,-.6,.6)
        yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); u=(xx/g-hx_)/rx; v=(yy/g-cy_)/ry; d2=u*u+v*v; nz=np.sqrt(np.clip(1-d2,.03,1)); E=np.dstack([u*.98,v*.50,nz]); 
        we=cv2.GaussianBlur((d2<1.03).astype(np.float32),(0,0),2.2)
        # twarz: normalne z trojkatow siatki
        if s.tri is None:
            sd=cv2.Subdiv2D((-4000,-4000,9000,9000)); P=[(float(p[0]),float(p[1])) for p in L]
            for p in P: sd.insert(p)
            A=np.array(P); T=[]
            for t in sd.getTriangleList().reshape(-1,3,2):
                i=[int(np.argmin(np.abs(A-p).sum(1))) for p in t]
                if max(np.abs(A[i[k]]-t[k]).sum() for k in range(3))<2 and max(np.linalg.norm(A[i[k]]-A[i[k-1]]) for k in range(3))<70: T.append(i)
            s.tri=np.array(T)
        a,b,c=L[s.tri[:,0]],L[s.tri[:,1]],L[s.tri[:,2]]; n=np.cross(b-a,c-a); n[n[:,2]<0]*=-1; vn=np.zeros((468,3),np.float32)
        for k in range(3): np.add.at(vn,s.tri[:,k],n)
        n=vn[s.tri].sum(1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-6; n[:,2]=np.abs(n[:,2])
        FN=np.zeros((H_*2,W_*2,3),np.float32); FM=np.zeros((H_*2,W_*2),np.float32); P=np.round(L[:,:2]*.5*16).astype(np.int32)
        for t,nn in zip(s.tri,n): cv2.fillConvexPoly(FN,P[t],nn.tolist(),shift=4); cv2.fillConvexPoly(FM,P[t],1.,shift=4)
        FM=cv2.erode(FM,np.ones((9,9)));FN*=FM[...,None]; w=cv2.GaussianBlur(FM,(0,0),4.5); FN=cv2.GaussianBlur(FN,(0,0),4.5); FN=cv2.resize(FN,(W_,H_),interpolation=cv2.INTER_AREA); w=cv2.resize(w,(W_,H_),interpolation=cv2.INTER_AREA)
        FN[...,0]+=0; wn=w[...,None]
        G=E*(1-.72*wn)+.72*FN                                       # siatka + elipsoida
        N=N/np.linalg.norm(N,axis=2,keepdims=True); G=G/np.linalg.norm(G,axis=2,keepdims=True); N=N*(1-we[...,None])+G*we[...,None]; N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-6
        k_=np.clip((N@KEY+.30)/1.30,0,1)**1.25; f_=np.clip(N@FILL,0,1); 
        # broda rzuca cien na szyje, swiatlo gasnie ku dolowi
        sz=np.exp(-(((xx/g-hx_-25)/(rx*.95))**2+((yy/g-(ch[1]+42))/48)**2)); k_=k_*(1-.45*sz*(1-we)); pad=1-.50*np.clip((yy/g-ch[1]-20)/430,0,1); k_=k_*pad
        S=k_[...,None]*KK_*s.k[0]+f_[...,None]*KF*s.k[1]+s.k[2]
        S=cv2.GaussianBlur(S,(0,0),1.6)
        # wygaszenie przepalen na skorze (czolo, nos)
        Y=cv2.GaussianBlur(cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(W_,H_),interpolation=cv2.INTER_AREA),(0,0),3).astype(np.float32); sp=np.clip(165/np.maximum(Y,1),.55,1)**.22; hi=np.clip((Y-150)/80,0,1)*we; hi=hi[...,None]*np.array((-.15,-.115,.015),np.float32)
        s.N=N; return S*(1-(1-sp)*we)[...,None]*(1+hi)*.91
if __name__=='__main__': pass
