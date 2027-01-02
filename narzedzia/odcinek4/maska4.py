import numpy as np,scipy.io.wavfile as w,sys
from scipy.signal import stft,istft
from scipy.ndimage import uniform_filter,maximum_filter1d,uniform_filter1d
d=w.read('v_wpe.wav')[1].astype(np.float32)/32768; s=w.read('v_ss.wav')[1].astype(np.float32)/32768; n=len(d); B=48000*60; N=1536; H=384; fq=np.fft.rfftfreq(N,1/48000)
V={'h':(.75,.5,.15,.42,170),'i':(.7,.35,.15,.6,150)}
O={k:np.zeros(n,np.float32) for k in V}
for i in range(0,n,B):
    a=max(0,i-4800); e=min(n,i+B+4800); D=stft(d[a:e],48000,nperseg=N,noverlap=N-H)[2]; S=stft(s[a:e],48000,nperseg=N,noverlap=N-H)[2]
    M=np.sqrt(uniform_filter(np.abs(S)**2,(3,3))/(uniform_filter(np.abs(D)**2,(3,3))+1e-12))
    el=10*np.log10((np.abs(S)**2).sum(0)+1e-12); ref=np.percentile(el,90); g=np.clip((el-(ref-38))/10,0,1); g=maximum_filter1d(g,9); g=uniform_filter1d(g,5)*.94+.06   # bramka: po slowie cisza
    for k,(p1,p2,f1,f2,xo) in V.items():
        q=np.interp(fq,[0,700,1800,24000],[0,0,1,1])[:,None]; p=p1*(1-q)+p2*q; fl=f1*(1-q)+f2*q
        cap=np.interp(fq,[0,250,400,20000],[2.5,2.5,1.3,1.3])[:,None]; Z=D*np.clip(M**p,fl,cap)*g
        if xo: x=(1/(1+(fq/xo)**6))[:,None]; Z=S*x*.9+Z*(1-x)
        y=istft(Z,48000,nperseg=N,noverlap=N-H)[1][:e-a]; O[k][i:min(i+B,n)]=y[i-a:i-a+min(B,n-i)]
for k,y in O.items(): w.write(f'u_{k}.wav',48000,(y.clip(-1,1)*32767).astype(np.int16))
