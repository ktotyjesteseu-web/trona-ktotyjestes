import subprocess,numpy as np
p=subprocess.Popen('ffmpeg -v error -i film.mp4 -vf "fps=2,crop=260:180:1560:60,scale=13:9:flags=area" -f rawvideo -pix_fmt bgr24 -',shell=True,stdout=subprocess.PIPE).stdout.read()
a=np.frombuffer(p,np.uint8).reshape(-1,9*13,3); a=np.median(a,1).astype(float); k=61; q=np.pad(a,((k//2,k//2),(0,0)),'edge'); s=np.stack([np.median(q[i:i+k],0) for i in range(len(a))]); w=np.hanning(41);w/=w.sum(); s=np.stack([np.convolve(np.pad(s[:,c],20,'edge'),w,'valid') for c in range(3)],1)
np.save('wall.npy',s); print(s[::120].round())
