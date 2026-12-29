from sc import *
S0=cv2.imread('th247.png'); x0,y0,x1,y1=500,360,1500,1080; a=S0[y0:y1,x0:x1]; h,w=a.shape[:2]
m=np.full((h,w),cv2.GC_PR_BGD,np.uint8); cx=875-x0
cv2.ellipse(m,(cx+5,160),(104,128),0,0,360,int(cv2.GC_PR_FGD),-1); cv2.ellipse(m,(cx+5,165),(74,108),0,0,360,int(cv2.GC_FGD),-1)
P=np.array([[cx-70,300],[cx+90,300],[cx+330,380],[cx+400,560],[cx+480,720],[cx-440,720],[cx-370,560],[cx-300,380]]); cv2.fillPoly(m,[P],int(cv2.GC_PR_FGD)); cv2.fillPoly(m,[np.array([[cx-60,320],[cx+90,320],[cx+270,420],[cx+260,700],[cx-220,700],[cx-230,420]])],int(cv2.GC_FGD))
m[:34]=0; m[34:300][:, :cx-112]=0; m[34:230][:, cx+122:]=0; m[34:74][:, :cx-76]=0; m[266:312][:, :cx-71]=0; m[215:300][:, :cx-100]=0; m[:, :20]=0
cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),7,cv2.GC_INIT_WITH_MASK)
M=((m==1)|(m==3)).astype(np.uint8)*255; n,l,st,_=cv2.connectedComponentsWithStats(M); M=(l==1+st[1:,4].argmax()).astype(np.uint8)*255
M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); M=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13))); M=cv2.erode(M,np.ones((3,3),np.uint8)); M=cv2.GaussianBlur(M,(0,0),1.6)
z=2.05; T=np.float32([[z,0,1395-(cx+5)*z],[0,z,60]]); A=cv2.warpAffine(a,T,(W,H),flags=cv2.INTER_CUBIC); Q=cv2.warpAffine(M,T,(W,H),flags=cv2.INTER_LINEAR)
A=cv2.convertScaleAbs(A,alpha=1.03); bg=cv2.add(BASE,R.radial(1400,560,1100,(.22,.15,.05)))
halo=cv2.subtract(cv2.GaussianBlur(cv2.dilate(Q,cv2.getStructuringElement(2,(17,17))),(0,0),7),Q); bg=cv2.add(bg,(halo[...,None]*np.array([.05,.62,.85])).clip(0,255).astype(np.uint8))
q=cv2.merge([Q]*3); im=cv2.add(cv2.multiply(bg,255-q,scale=1/255),cv2.multiply(A,q,scale=1/255))
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); Y=(1,.77,0)
rr(c,85,78,560,82,14); c.set_source_rgba(*Y,1); c.fill(); tx(c,"XANAX · RELANIUM · CLONAZEPAM",365,132,33,(.04,.04,.04),1,fo="Source Sans 3",b=True,sp=0,mx=520)
tx(c,"MIAŁY BYĆ",85,395,225,TXT,1,-1,mx=860); tx(c,"4 TYGODNIE",85,650,225,Y,1,-1,mx=930)
tx(c,"BIERZESZ LATA?",85,820,120,TXT,1,-1,mx=800); tx(c,"KTO TY JESTEŚ",290,1003,62,TXT,1,-1); font(c,"Anton",62); tx(c,"?",290+tw(c,"KTO TY JESTEŚ",1)+2,1003,62,Y,1,-1)
b=R.buf(s); im=cv2.add(cv2.multiply(im,255-cv2.merge([b[:,:,3]]*3),scale=1/255),b[:,:,:3].copy())
old=cv2.resize(cv2.imread('../sylwester/miniatura-sylwester.jpg'),(W,H),interpolation=cv2.INTER_CUBIC); mm=np.zeros((H,W),np.uint8); cv2.circle(mm,(167,965),93,255,-1); im[mm>0]=old[mm>0]
cv2.imwrite('mini.png',im); cv2.imwrite('miniatura-xanax.jpg',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA),[1,92])
