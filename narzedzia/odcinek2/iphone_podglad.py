import cv2,numpy as np,subprocess,onnxruntime as o
W,H=1920,1080; F='/mnt/user-data/uploads/IMG_5812.mov'; A,D=22.2,15
p=subprocess.Popen(f'ffmpeg -v error -ss {A} -t {D} -i {F} -vf "fps=30,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=bgr24" -f rawvideo -',shell=True,stdout=subprocess.PIPE)
q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -ss {A} -t {D} -i {F} -map 0:v -map 1:a -af "highpass=f=75,equalizer=f=280:t=q:w=1:g=-2,equalizer=f=4200:t=q:w=1:g=3.5,acompressor=threshold=-45dB:ratio=3:attack=8:release=140:makeup=4,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest podglad.mp4',shell=True,stdin=subprocess.PIPE)
S=o.InferenceSession('/home/claude/benzo2/rvm.onnx'); r=[np.zeros((1,1,1,1),np.float32)]*4
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); n=cv2.resize(np.random.default_rng(3).normal(0,1,(18,32)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
L=.10+.75*np.exp(-(((xx-1380)/620)**2+((yy-380)/560)**2)); L*=1+.07*n; bg=np.dstack([20*L+8,62*L+9,112*L+10])
z=1.22; M=np.float32([[z,0,960-905*z],[0,z,70-110*z]]); i=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); x=f[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255
    _,a,*r=S.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.4],np.float32)})
    m=(a[0,0].clip(0,1)*255).astype(np.uint8); m=cv2.min(m,cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(21,21))),cv2.getStructuringElement(2,(13,13))))
    f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255; m=cv2.warpAffine(m,M,(W,H)).astype(np.float32)/255; m=np.clip((m-.15)/.8,0,1)[...,None]
    g=(f*1.12)**1.16; Y=g@np.float32([.114,.587,.299]); g=Y[...,None]+(g-Y[...,None])*.90
    im=(bg*(1-m)+g.clip(0,1)*255*m); im*=(1-.45*np.clip((yy-820)/300,0,1))[...,None]; im=im.clip(0,255).astype(np.uint8)
    q.stdin.write(im.tobytes()); i+=1
    if i==200: cv2.imwrite('pod.jpg',im)
q.stdin.close(); q.wait(); print(i)
