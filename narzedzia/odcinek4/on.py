import numpy as np,json,scipy.io.wavfile as w
x=w.read('v48.wav')[1].astype(float)/32768; e=10*np.log10((x[:len(x)//480*480].reshape(-1,480)**2).mean(1)+1e-12); e[e<-90]=-90
s=np.convolve(e,np.ones(3)/3,'same'); ref=np.percentile(e[20000:98000],92); th=ref-27; on=s>th; n=len(on); print('ref',ref,'th',th)
def runs(v):
    d=np.diff(np.r_[0,v.astype(int),0]); return list(zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]))
W_=[q for s_ in json.load(open('tr.json')) for q in s_['w']]
cov=np.zeros(n,bool)
for a,b,_ in W_: cov[max(0,int((a-.12)*100)):int((b+.18)*100)]=1
raw=w.read('calosc.wav')[1].astype(float)/32768; er=10*np.log10((raw[:n*480].reshape(-1,480)**2).mean(1)+1e-12)
for a,b in runs(~on):       # lacz krotkie dziury
    if b-a<12: on[a:b]=1
bad=[]
for a,b in runs(on):
    c=cov[a:b].mean()
    if b-a<7 and c<.99 or c<.35: on[a:b]=0; bad.append((a/100,b/100,round(float(e[a:b].max()-ref)),round(float(c),2)))
print('usuniete',[x for x in bad if 184<x[0]<987])
# halasy w surowym w ciszach
r2=np.percentile(er[20000:98000],92); z=(er>r2-22)&~on
print('halas w ciszy (raw)',[(a/100,b/100,round(float(er[a:b].max()-r2))) for a,b in runs(z) if b-a>=8 and 184<a/100<987])
on2=on.copy()
for a,b in runs(on): on2[max(0,a-5):min(n,b+9)]=1
np.save('on.npy',on2); print('cisze>40:',sum(1 for a,b in runs(~on2) if b-a>=40 and 184<a/100<986), 'mowa s',on2[18400:98600].sum()/100)
