import numpy as np,scipy.io.wavfile as w
from scipy.signal import stft,istft
from scipy.ndimage import uniform_filter
d=w.read('wpe.wav')[1].astype(np.float32); d=d/(32768 if abs(d).max()>2 else 1); s=w.read('ss.wav')[1].astype(np.float32)/32768; L=int(.003*48000); s=np.concatenate([np.zeros(L,np.float32),s]); n=min(len(d),len(s)); d,s=d[:n],s[:n]
# dokladne wyrownanie
def al(a,b,t):
    i=t*48000; p=a[i:i+48000*8]; q=b[i:i+48000*8]; X=np.fft.irfft(np.fft.rfft(p,2**20)*np.conj(np.fft.rfft(q,2**20))); k=int(np.argmax(np.abs(X))); k=k-2**20 if k>2**19 else k; return k,X[k]/np.sqrt((p**2).sum()*(q**2).sum())
print([al(d,s,t) for t in (210,400,600,900)])
k=int(np.median([al(d,s,t)[0] for t in (210,300,400,500,600,700,900)])); s=np.roll(s,k); g=np.sqrt((d[48000*200:]**2).mean()/(s[48000*200:]**2).mean()); s*=g
O={}
B=48000*60; N=1536; H=384
for nm in ('m','mb','mix'): O[nm]=np.zeros(n,np.float32)
for i in range(0,n,B):
    a=max(0,i-4800); e=min(n,i+B+4800); D=stft(d[a:e],48000,nperseg=N,noverlap=N-H)[2]; S=stft(s[a:e],48000,nperseg=N,noverlap=N-H)[2]
    M=np.sqrt(uniform_filter(np.abs(S)**2,(3,3))/(uniform_filter(np.abs(D)**2,(3,3))+1e-12)); fq=np.fft.rfftfreq(N,1/48000)
    m1=np.clip(M,.03,1.0); cap=np.interp(fq,[0,250,400,20000],[3.,3.,1.6,1.6])[:,None]; m2=np.clip(M,.03,cap)
    for nm,Z in (('m',D*m1),('mb',D*m2),('mix',.5*D*m2+.5*S)):
        y=istft(Z,48000,nperseg=N,noverlap=N-H)[1][:e-a]; O[nm][i:min(i+B,n)]=y[i-a:i-a+min(B,n-i)]
for nm,y in O.items(): w.write(f'v_{nm}.wav',48000,(y.clip(-1,1)*32767).astype(np.int16))
w.write('v_ss.wav',48000,(s.clip(-1,1)*32767).astype(np.int16)); w.write('v_wpe.wav',48000,(d.clip(-1,1)*32767).astype(np.int16))
