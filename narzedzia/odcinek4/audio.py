from plan import *
import subprocess,wave
SR=48000
def rd(f,af=None): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,*(["-af",af] if af else []),"-ac","2","-ar",str(SR),"-f","f32le","-"]),np.float32).reshape(-1,2).astype(np.float64)
v=rd('v48.wav')
g_=np.repeat(np.convolve(np.pad(on.astype(float),4,'edge'),np.ones(9)/9,'valid'),480); g_=np.pad(g_,(0,max(0,len(v)-len(g_))))[:len(v)]; v*=(.02+.98*g_)[:,None]
W_w=wave.open('gate.wav','wb'); W_w.setnchannels(2);W_w.setsampwidth(2);W_w.setframerate(SR);W_w.writeframes((v*32767).clip(-32768,32767).astype('<i2').tobytes());W_w.close()
v=rd('gate.wav',"highpass=f=65,equalizer=f=420:t=q:w=1.1:g=-2.5,equalizer=f=3200:t=q:w=1.1:g=3,equalizer=f=9000:t=q:w=.8:g=2,acompressor=threshold=-24dB:ratio=2.6:attack=10:release=160:makeup=1,deesser=i=0.3")
N=int(DUR*SR); o=np.zeros((N,2)); fd=int(.006*SR); ram=np.linspace(0,1,fd)[:,None]
for a,b,q in SEG:
    x=v[int(a*SR):int(b*SR)].copy(); x[:fd]*=ram; x[-fd:]*=ram[::-1]; i=round(q*SR); o[i:i+len(x)]+=x[:N-i]
wav=(o*32767).clip(-32768,32767).astype('<i2').tobytes(); W_=wave.open('glos.wav','wb'); W_.setnchannels(2);W_.setsampwidth(2);W_.setframerate(SR);W_.writeframes(wav);W_.close()
j=subprocess.run(["ffmpeg","-hide_banner","-i","glos.wav","-af","loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr; j=json.loads(j[j.rindex('{'):]); G=10**((-14.6-float(j['input_i']))/20); print(j['input_i'],'wzm',round(20*np.log10(G),1)); o*=G
# podklad: miekki pad (wlasna synteza)
def pad(d,ak,seed=1):
    n=int(d*SR); t=np.arange(n)/SR; y=np.zeros((n,2)); L=8.
    for k in range(int(d/L)+2):
        c=ak[k%len(ak)]; e=np.clip(1-np.abs(t-k*L)/L,0,1); e=np.sin(e*np.pi/2)**2; ix=np.nonzero(e)[0]
        if not len(ix): continue
        s=slice(ix[0],ix[-1]+1); tt=t[s]
        for f in c:
            for h,am in ((1,1),(2,.32),(3,.10)):
                for ch,dt in ((0,.9985),(1,1.0015)): y[s,ch]+=np.sin(2*np.pi*f*h*dt*tt+f*h+ch)*am*e[s]/len(c)*(180/f)**.4*(1+.15*np.sin(2*np.pi*.13*tt+f))
    return y/np.abs(y).max()
AK=[(73.4,110,146.8,174.6,220),(58.3,116.5,146.8,174.6,233.1),(87.3,130.8,174.6,220,261.6),(65.4,130.8,164.8,196,261.6)]
def podk(a,b,db,fi=2.,fo=3.):
    a=max(a,0);b=min(b,DUR); y=pad(b-a,AK); n=len(y); e=np.ones(n); f1,f2=int(fi*SR),int(fo*SR); e[:f1]=np.linspace(0,1,f1)**1.5; e[-f2:]*=np.linspace(1,0,f2)**1.5; i=int(a*SR); y=(y*e[:,None])[:N-i]; o[i:i+len(y)]+=y*10**(db/20)
AKC=[(65.4,98,130.8,155.6,196),(58.3,87.3,116.5,146.8,174.6),(51.9,103.8,130.8,155.6,207.7),(49,98,123.5,146.8,196)]
podk(0,TI+INTRO+5,-26,.3,4)
AKW=AK; AK=AKC; podk(m(342.4)-1,m(353.0)+1,-26,3,3); AK=AKW
podk(m(939.6)-1.5,DUR,-26,4,4)
for x in S:
    if x[0]=='s' and x[1]>30 and x[3] not in('ranek','zamek2'): podk(x[1]-.8,min(x[2]+.8,DUR),-31,1.,1.)
def dod(x,t,g=1.): i=int(t*SR); x=x[:N-i]; o[i:i+len(x)]+=x*g
dod(rd('../sylwester/intro_a.wav'),TI,4); dod(rd('../sylwester/outro_a.wav'),KONIEC,4)
def szum(d,f0,f1):
    n=int(d*SR); x=np.random.default_rng(1).standard_normal(n); k=np.linspace(f0,f1,n); y=np.zeros(n); lp=bp=0.; a=2*np.sin(np.pi*np.minimum(k,9000)/SR)
    for i in range(n): lp+=a[i]*bp; hp=x[i]-lp-.7*bp; bp+=a[i]*hp; y[i]=bp
    y=y/np.abs(y).max()*np.sin(np.linspace(0,np.pi,n))**1.5; return np.stack([y,y],1)
sz=szum(.55,350,2600); t=np.arange(int(.10*SR))/SR; pk=np.sin(2*np.pi*880*t)*np.exp(-t*55); pk=np.stack([pk,pk],1)
tb=np.arange(int(.9*SR))/SR; bum=np.sin(2*np.pi*(52*tb+9*np.exp(-tb*9)))*np.exp(-tb*4.6); bum=np.stack([bum,bum],1)
for x in S:
    if x[0]=='s': dod(sz,max(x[1]-.28,0),.055)
    elif x[0] in 'pbe': dod(sz,max(x[1]-.1,0),.026)
    if x[0]=='p':
        for l in x[3][1:]: dod(pk,x[1]+l[0],.020)
    if x[0]=='d':
        for l in x[3]: dod(bum,x[1]+max(l[0],0),.17)
    if x[0]=='c':
        for l in x[3]: dod(pk,x[1]+max(l[0],0),.012)
    if x[0]=='k': dod(pk,x[1]+(x[2]-x[1])*.45,.09); dod(pk,x[1]+(x[2]-x[1])*.7,.09)
o.astype('<f4').tofile('mix.f32')
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","mix.f32","-af","alimiter=limit=0.84:attack=3:release=60:level=false","-c:a","pcm_s16le","mix.wav"],check=True)
print(subprocess.run("ffmpeg -hide_banner -i mix.wav -af loudnorm=print_format=summary -f null - 2>&1 | grep Input",shell=True,capture_output=True,text=True).stdout)
