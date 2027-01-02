import numpy as np,scipy.io.wavfile as w
from scipy.signal import stft,istft
from scipy.ndimage import gaussian_filter1d,maximum_filter1d
d=w.read('wpe.wav')[1].astype(np.float32); d=d/(32768 if abs(d).max()>2 else 1); s=w.read('ss.wav')[1].astype(np.float32)/32768; s=np.concatenate([np.zeros(144,np.float32),s]); n=min(len(d),len(s)); d,s=d[:n],s[:n]
i=300*48000; p=d[i:i+480000]; q=s[i:i+480000]; X=np.fft.irfft(np.fft.rfft(p,2**20)*np.conj(np.fft.rfft(q,2**20))); k=int(np.argmax(abs(X))); k=k-2**20 if k>2**19 else k; s=np.roll(s,k); s*=np.sqrt((d[48000*200:]**2).mean()/(s[48000*200:]**2).mean()); print('przes',k)
N,H,B=2048,256,48000*60; fq=np.fft.rfftfreq(N,1/48000); ed=np.r_[0,np.geomspace(90,24000,30)]; c=np.sqrt(np.maximum(ed[:-1],50)*ed[1:]); bi=np.clip(np.digitize(fq,ed)-1,0,29); O=np.zeros(n,np.float32)
def bands(Z): P=abs(Z)**2; return np.stack([P[bi==b].mean(0) if (bi==b).any() else P[0]*0+1e-12 for b in range(30)])
for i in range(0,n,B):
    a=max(0,i-9600); e=min(n,i+B+9600); D=stft(d[a:e],48000,nperseg=N,noverlap=N-H)[2]; S=stft(s[a:e],48000,nperseg=N,noverlap=N-H)[2]
    g=.5*10*np.log10((gaussian_filter1d(bands(S),2,1)+1e-10)/(gaussian_filter1d(bands(D),2,1)+1e-10)); g=np.clip(g,-11,1.5)
    for t in range(1,g.shape[1]): g[:,t]=np.maximum(g[:,t],g[:,t-1]-1.3)      # lagodne opadanie
    g=gaussian_filter1d(gaussian_filter1d(g,1.5,1),1.0,0)
    el=10*np.log10((abs(S)**2).sum(0)+1e-12); r=np.percentile(el,90); v=gaussian_filter1d(maximum_filter1d(np.clip((el-(r-40))/12,0,1),25),6); g=g-22*(1-v)
    G=np.stack([np.interp(fq,c,g[:,t]) for t in range(g.shape[1])],1); y=istft(D*10**(G/20),48000,nperseg=N,noverlap=N-H)[1][:e-a]; O[i:min(i+B,n)]=y[i-a:i-a+min(B,n-i)]
w.write('n1.wav',48000,(O.clip(-1,1)*32767).astype(np.int16)); w.write('n2.wav',48000,(s.clip(-1,1)*32767).astype(np.int16))
