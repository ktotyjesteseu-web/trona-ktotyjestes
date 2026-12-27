"""dokleja plansze do gotowych czesci: dolacz.py nazwa SY|SW"""
import sys; n,k=sys.argv[1:3]
from silnik import *; import plansza as P, os
D=3.0
def fr(i): return P.plansza(k,i/FPS,i)
czesc(f'{n}-p',fr,'x',0,int(D*FPS))
N=int(cv2.VideoCapture(f'{n}-0.mp4').get(7)+cv2.VideoCapture(f'{n}-1.mp4').get(7)); dur=N/FPS+D
# dzwiek: istniejace pcm + ciche wybrzmienie muzyki pod plansza
a=np.fromfile(f'{n}.pcm','<i2').reshape(-1,2).astype(float); m0=int(N/FPS*SR); t=int(D*SR)
mu=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-stream_loop","-1","-ss",str(10),"-t",str(D+.7),"-i","/home/claude/rolka-przewodnik/m.mp3","-ac","2","-ar",str(SR),"-f","f32le","-"]),np.float32).reshape(-1,2).astype(float)
o=np.zeros((m0+t,2)); o[:min(m0,len(a))]=a[:m0]; k0=m0-int(.7*SR); mu=mu[:len(o)-k0]; mu=mu/np.sqrt((mu**2).mean())*10**(-31/20)*32767; e=np.ones(len(mu)); q=int(.7*SR); e[:q]=np.linspace(0,1,q); e[-q:]=np.linspace(1,0,q); o[k0:k0+len(mu)]+=mu*e[:,None]
o.clip(-32768,32767).astype('<i2').tofile(f'{n}-k.pcm')
open(f'{n}-k.txt','w').write(f"file '{n}-0.mp4'\nfile '{n}-1.mp4'\nfile '{n}-p-x.mp4'\n")
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',f'{n}-k.txt','-f','s16le','-ar',str(SR),'-ac','2','-i',f'{n}-k.pcm','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','21','-maxrate','4500k','-bufsize','9000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',f'{n}-v3.mp4'],check=True)
