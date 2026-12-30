import sys
A=sys.argv[:]; 
from plan import *
import subprocess,os
NF=18591; SH=(NF,540,960)
need=np.zeros(NF,bool)
for a,b,q in SEG:
    for j in range(round(a*F),min(NF,round(b*F)+1)):
        t=q+j/F-a
        if any(x[0]=='s' and x[1]+.3<t<x[2]-.3 for x in S): continue
        need[max(0,j-1):j+2]=True
if A[1]=='init':
    M=np.memmap('mat.u8',np.uint8,'w+',shape=SH); done=np.zeros(NF,bool)
    for k,off in ((0,0),(1,372*25)):
        p=subprocess.Popen(["ffmpeg","-v","error","-i",f"mat{k}.mkv","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE); i=off
        while True:
            b=p.stdout.read(540*960)
            if len(b)<540*960: break
            M[i]=np.frombuffer(b,np.uint8).reshape(540,960); done[i]=True; i+=1
        print(k,i-off)
    np.save('done.npy',done); rem=need&~done; print('trzeba',need.sum(),'zostalo',rem.sum()); ix=np.nonzero(rem)[0]; print('polowa',ix[len(ix)//2])
else:
    import onnxruntime as o
    k,lo,hi=map(int,A[1:4]); M=np.memmap('mat.u8',np.uint8,'r+',shape=SH); rem=need&~np.load('done.npy'); so=o.SessionOptions(); so.intra_op_num_threads=1; Se=o.InferenceSession('rvm.onnx',so)
    ix=[i for i in np.nonzero(rem)[0] if lo<=i<hi]; runs=[]
    for i in ix:
        if runs and i-runs[-1][1]<20: runs[-1][1]=i
        else: runs.append([i,i])
    n=0
    for a,b in runs:
        s=max(0,a-10); r_=[np.zeros((1,1,1,1),np.float32)]*4
        p=subprocess.Popen(["ffmpeg","-v","error","-threads","1","-ss",f"{max(0,s/25-.004):.3f}","-i","film.mp4","-frames:v",str(b-s+1),"-vf","fps=25:start_time=0,scale=960:540:flags=area","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
        for j in range(s,b+1):
            d=p.stdout.read(540*960*3)
            if len(d)<540*960*3: break
            x=np.frombuffer(d,np.uint8).reshape(540,960,3).transpose(2,0,1)[None].astype(np.float32)/255
            _,al,*r_=Se.run(None,{'src':x,'r1i':r_[0],'r2i':r_[1],'r3i':r_[2],'r4i':r_[3],'downsample_ratio':np.array([.5],np.float32)})
            if j>=a: M[j]=(al[0,0]*255).round().astype(np.uint8); n+=1
            if n%500==0: print(k,n,len(ix),flush=True)
        p.stdout.close(); p.wait()
    M.flush(); print(k,'KONIEC',n,flush=True)
