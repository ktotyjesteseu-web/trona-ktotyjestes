"""Rolki z przebitkami: ujecia Marka na pelnym ekranie + animacje w stylu rolki o ebooku."""
import sys,re,subprocess,math,random,numpy as np,cv2,cairocffi as cairo
sys.path.insert(0,'/home/claude/rolka-przewodnik')
import rolka as R
from rolka import Fr,fig,sit,font,text,tw,ss,eo,cl,lerp,GL,GOLD,TXT,MUT,AMB,BASE,WARM,COLD,W,H,FPS,limb,glass,liquid
RED=(1.0,.36,.28); FL=1235
src=open('/home/claude/trona-ktotyjestes/narzedzia/rolki/rolki_tiktok.py').read()
_n={}; exec(src.split("from faster_whisper")[0],_n); K={k[0]:k for k in _n['K']}; SW=_n['SW']; seg=_n['seg']
KADR={}
def tnij(nm):
    """czysty montaz bez napisow (te same ciecia co wersja 1): wideo pelny kadr 9:16, dzwiek wav"""
    _,f,Rg,_,_=K[nm]; segs=[s for a,b in Rg for s in seg(f,a,b)]
    crop=KADR.get(f) or ("864:1080:508:0" if f!=SW else "576:720:477:0")
    inp=[];fc="";n=len(segs)
    for i,(a,b) in enumerate(segs):
        inp+=["-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i",f]
        fc+=f"[{i}:v]crop={crop},scale=1080:1350:flags=lanczos,setsar=1,fps=30[v{i}];[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={max(b-a-.012,0):.3f}:d=0.012[a{i}];"
    fc+="".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a];[a]loudnorm=I=-14:TP=-1.5:LRA=9[al];[v]unsharp=5:5:0.5[vv]"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*inp,"-filter_complex",fc,"-map","[vv]","-map","[al]","-c:v","libx264","-preset","veryfast","-crf","14","-g","15","-c:a","pcm_s16le","-ar","48000",f"{nm}-czysty.mov"],check=True)
class Twarz:
    def __init__(s,nm): s.c=cv2.VideoCapture(f"{nm}-czysty.mov"); s.i=-1; s.n=int(s.c.get(7)); s.f=None
    def get(s,i):
        i=min(i,s.n-1)
        if i<s.i or i>s.i+40: s.c.set(1,i); s.i=i-1
        while s.i<i:
            ok,f=s.c.read(); s.i+=1
            if ok: s.f=f
        return s.f
TOP=466
_y=np.arange(H); _m=np.clip((_y-TOP)/120,0,1)**.8*(1-np.clip((_y-1240)/420,0,1)**.9*.92); _m[_y>=TOP+1348]=0
MASKA=(255*_m).astype(np.uint8)[:,None,None].repeat(W,1).repeat(3,2)
def twarz(T,i,z,cy=1000,dx=0,dy=0):
    """Marek pod pasem na tytul; gora i dol wtapiaja sie w ciemne tlo; plynne zblizenie"""
    im=T.get(i); oy=TOP*z+cy*(1-z)+dy; M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,oy]])
    im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    return cv2.add(cv2.multiply(im,MASKA,scale=1/255),cv2.multiply(cv2.add(BASE,WARM),255-MASKA,scale=1/255))
def pudelko(c,l,y,sz,p,col=GL):
    font(c,"Anton",sz); w=tw(c,l,1); x=W/2-w/2-26; c.set_source_rgba(.043,.043,.043,.94*p); c.rectangle(x,y-sz*1.02,(w+52)*p,sz*1.3); c.fill()
    c.save(); c.rectangle(x,y-sz*1.3,(w+52)*p,sz*1.8); c.clip(); c.set_source_rgba(*col,1); text(c,l,W/2,y,1); c.restore()
def napis(c,t,CAP,y=1400,dur=99):
    """CAP: [(poczatek,[(slowo,t)..],zlote slowo)]; slowa wskakuja z glosem"""
    for k,(a,ws,hi) in enumerate(CAP):
        b=CAP[k+1][0] if k+1<len(CAP) else dur
        if not a<=t<b or not ws: continue
        sz=118; font(c,"Anton",sz); full=" ".join(w for w,_ in ws); L=tw(c,full,1.5)
        if L>930: sz*=930/L; font(c,"Anton",sz)
        x=W/2-tw(c,full,1.5)/2
        for w,s in ws:
            p=eo(t,s-.05,s+.10); ww=tw(c,w,1.5)
            if p>0:
                c.save(); c.translate(x+ww/2,y-sz*.35); q=1+.16*(1-p); c.scale(q,q); c.translate(-ww/2,sz*.35)
                c.set_line_join(cairo.LINE_JOIN_ROUND)
                for col,lw in (((.03,.03,.03),20),(GL if w==hi else TXT,0)):
                    xx=0
                    for ch in w:
                        c.move_to(xx,0); c.set_source_rgba(*col,p)
                        if lw: c.text_path(ch); c.set_line_width(lw); c.stroke()
                        else: c.show_text(ch)
                        xx+=c.text_extents(ch)[4]+1.5
                c.restore()
            x+=ww+tw(c," ",1.5)+1.5
def ruch(im,t,cuts):
    """szybkie zblizenie + blysk na cieciu zamiast czerni"""
    for q in cuts:
        if 0<=t-q<.20:
            e=(1-(t-q)/.20)**2; z=1+.10*e; im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,800*(1-z)]]),(W,H)); im=cv2.convertScaleAbs(im,alpha=1+.55*e)
    return im
def koniec(im,i): return cv2.subtract(cv2.add(cv2.multiply(im,R.VIG,scale=1/255),R.GR[i%6]),(4,4,4,0))
# ---- dzwiek
SR=48000
def szum(d,f0,f1,v):
    n=int(d*SR); x=np.random.default_rng(1).standard_normal(n); k=np.linspace(f0,f1,n); y=np.zeros(n); lp=0.;bp=0.
    a=2*np.sin(np.pi*np.minimum(k,9000)/SR)
    for i in range(n): lp+=a[i]*bp; hp=x[i]-lp-.7*bp; bp+=a[i]*hp; y[i]=bp
    return y/np.abs(y).max()*np.sin(np.linspace(0,np.pi,n))**1.5*v
def uderz(v,f=58,d=.55):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+38*(1-np.exp(-t*26))/26))*np.exp(-t*8)*v
def pyk(v,f=1300): t=np.arange(int(.09*SR))/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*60)*v
def dzwiek(nm,dur,efekty,m0=0.,mv=.10):
    rd=lambda *a: np.frombuffer(subprocess.check_output(["ffmpeg","-v","error",*a,"-ac","2","-ar",str(SR),"-f","f32le","-"]),np.float32).reshape(-1,2).astype(float)
    n=int(dur*SR); g=rd("-i",f"{nm}-czysty.mov"); o=np.zeros((n,2)); m=min(n,len(g)); o[:m]+=g[:m]
    mu=rd("-stream_loop","-1","-ss",str(m0),"-t",str(dur+.1),"-i","/home/claude/rolka-przewodnik/m.mp3")[:n]; mu/=np.sqrt((mu**2).mean())+1e-9
    env=np.ones(len(mu)); k=int(.7*SR); env[-k:]*=np.linspace(1,0,k); env[:2400]*=np.linspace(0,1,2400)
    o[:len(mu)]+=mu*(10**(-31/20))*(mv/.10)*env[:,None]
    for t,s in efekty:
        i=int(max(t,0)*SR); s=s[:n-i]; o[i:i+len(s)]+=s[:,None]
    o=np.tanh(o*1.02)*.97; (o*32767).clip(-32768,32767).astype("<i2").tofile(f"{nm}.pcm")
def render(nm,frame,dur,czesci=2):
    N=int(dur*FPS); q=[(k*N//czesci,(k+1)*N//czesci) for k in range(czesci)]
    P=[subprocess.Popen([sys.executable,sys.argv[0],*([nm] if nm!='halt' else []),'czesc',str(k),*map(str,q[k])]) for k in range(czesci)]
    assert all(p.wait()==0 for p in P)
    open(f'{nm}.txt','w').write("".join(f"file '{nm}-{k}.mp4'\n" for k in range(czesci)))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',f'{nm}.txt','-f','s16le','-ar',str(SR),'-ac','2','-i',f'{nm}.pcm','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','21','-maxrate','4500k','-bufsize','9000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',f'{nm}-v2.mp4'],check=True)

def czesc(nm,frame,k,a,b):
    cv2.setNumThreads(1); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'{nm}-{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0
