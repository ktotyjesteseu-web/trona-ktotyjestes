"""python3 film.py klatki t1 t2 ... | czesc k a b | wszystko"""
import subprocess,time
from plan import *
import sc; from sc import *; import kadr as KK
cv2.setNumThreads(1); N=int(round(DUR*F))
KARTA=cv2.imread('intro.png')
class Zr:
    def __init__(s,t0): s.p=None; s.i=0; s.start(t0)
    def start(s,t0):
        if s.p: s.p.kill(); s.p.wait()
        s.i=round(t0*F); s.p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{max(0,s.i/F-.004):.3f}","-i","film.mp4","-vf","fps=25:start_time=0,hqdn3d=1.2:1:3:3","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE,bufsize=1920*1080*3*2); s.f=None; s.n=s.i
    def get(s,t):
        j=round(t*F)
        if s.f is not None and j==s.n-1: return s.f
        if j<s.n or j>s.n+60: s.start(t)
        while s.n<=j:
            b=s.p.stdout.read(1920*1080*3)
            if len(b)<1920*1080*3: return s.f
            s.f=np.frombuffer(b,np.uint8).reshape(1080,1920,3); s.n+=1
        return s.f
OUT=None
def karta(u):
    z=1+.010*u; c=cv2.warpAffine(KARTA,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);
    return cv2.convertScaleAbs(c,alpha=min(1,u/.35,(4-u)/.3))
def outro(u):
    global OUT
    if OUT is None:
        cc=cv2.VideoCapture('../sylwester/outro.mp4'); OUT=[]
        while True:
            ok,f=cc.read()
            if not ok: break
            OUT.append(f)
    return OUT[min(int(u*F),len(OUT)-1)]
def klatka(i,Z):
    t=i/F
    if t>=KONIEC: return outro(t-KONIEC)
    if TI<=t<TI+INTRO: return karta(t-TI)
    full=None
    for x in S:
        if x[0]=='s' and x[1]<=t<x[2]:
            u=t-x[1]; d=x[2]-x[1]; al=min(1,(u+.04)/.24,(d-u)/.24); full=getattr(sc,x[3])(u,d,x[4])
            if al>=1: return full
            break
    a,b,q,_=[s for s in SEG if s[2]<=t+1e-6][-1]; f=Z.get(min(a+t-q,b-.04)); k,z=uj(t)
    pan=[x for x in S if x[0]=='p' and x[1]<=t<x[2]]; dx=0
    if pan: x=pan[0]; u=t-x[1]; d=x[2]-x[1]; dx=(330 if k=='M' else 300)*ss(u,0,.45)*(1-ss(u,d-.45,d))
    im=KK.kadr(f,k,z,dx)
    if pan: im=panel(im,u,d,x[3],kol=x[4])
    for x in S:
        if x[1]<=t<x[2]:
            if x[0]=='b': im=pasek(im,t-x[1],x[2]-x[1],x[3],x[4])
            if x[0]=='k': im=klik(im,t-x[1],x[2]-x[1])
    if full is not None: im=cv2.addWeighted(full,al,im,1-al,0)
    if TI+INTRO<=t<TI+INTRO+.3: im=cv2.convertScaleAbs(im,alpha=(t-TI-INTRO)/.3)
    if KONIEC-.3<t: im=cv2.convertScaleAbs(im,alpha=max(0,(KONIEC-t)/.3))
    return im
if __name__=='__main__':
    if sys.argv[1]=='klatki':
        Z=Zr(0); o=[]
        for t in map(float,sys.argv[3:]): o.append(cv2.resize(klatka(int(t*F),Z),(640,360),interpolation=cv2.INTER_AREA)); cv2.putText(o[-1],f"{t:.1f}",(570,350),0,.6,(0,255,255),2)
        while len(o)%3: o.append(o[-1]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)])); Z.p.kill()
    if sys.argv[1]=='czesc':
        k,a,b=map(int,sys.argv[2:5]); t0=time.time(); Z=Zr(max([s[0]+a/F-s[2] for s in SEG if s[2]<=a/F][-1],0))
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-profile:v','high','-g','50','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'cz{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):
            p.stdin.write(klatka(i,Z).tobytes())
            if i%250==0: print(k,i-a,b-a,round(time.time()-t0),flush=True)
        p.stdin.close(); p.wait(); Z.p.kill(); print(k,'KONIEC',flush=True)
