import sys,numpy as np,soundfile as sf
from nara_wpe.wpe import wpe
from nara_wpe.utils import stft,istft
x,r=sf.read(sys.argv[1],dtype='float64'); x=x.reshape(len(x),-1).T; B=48000*30; H=48000*2; out=np.zeros_like(x[0]); w_=np.zeros_like(out); i=0
while i<x.shape[1]:
    b=x[:,i:i+B]; Y=stft(b,size=1536,shift=384).transpose(2,0,1); Z=wpe(Y,taps=12,delay=3,iterations=3,statistics_mode='full').transpose(1,2,0); z=istft(Z,size=1536,shift=384)[0][:b.shape[1]]
    f=np.ones(len(z)); 
    if i: f[:H]=np.linspace(0,1,H)[:len(f)]
    if i+B<x.shape[1]: f[-H:]=np.linspace(1,0,H)
    out[i:i+len(z)]+=z*f; w_[i:i+len(z)]+=f; i+=B-H
sf.write(sys.argv[2],out/np.maximum(w_,1e-3),48000); print('wpe ok')
