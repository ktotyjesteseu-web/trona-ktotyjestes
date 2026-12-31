"""python3 rolki.py NAZWA still|render – pionowe rolki z odcinka benzo"""
import sys,os,json; NM=sys.argv[1]; ARG=sys.argv[2:]; sys.argv=[sys.argv[0]]+ARG
sys.path.insert(0,'/home/claude/tt/v2'); os.chdir('/home/claude/benzo2')
from silnik import *; import silnik, plansza as PL
PL.TYT['XA']="Kiedy to minie? Odstawianie benzodiazepin"
sin,cos,pi=math.sin,math.cos,math.pi
WD=[(a,b,w.strip()) for s in json.load(open('tr.json')) for a,b,w in s['w']]
rms=np.load('rms.npy'); on=rms>-46
POP={'3':'trzy','Xanax.':'Xanaxu.','złamałem,':'złamałem.','stres':'stres,'}
def P(c,col=GL,a=1.,lw=7): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col,a); c.set_line_width(lw); c.new_path()
def rr(c,x,y,w,h,r=18): c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def tx(c,s,x,y,sz,col=GL,a=1.,mx=960,fo="Anton",b=False):
    if a<=0: return
    font(c,fo,sz,b); w=tw(c,s,1)
    if w>mx: font(c,fo,sz*mx/w,b)
    c.set_source_rgba(*col,a); text(c,s,x,y,1)
def wj(c,s,x,y,sz,col,p,**k): tx(c,s,x,y+(1-p)*26,sz,col,p,**k)
def tlo(k=WARM,pod=.55):
    f=Fr(cv2.add(BASE,k))
    if pod: f.add(lambda c:(c.rectangle(0,FL,W,3),c.set_source_rgba(*GOLD,pod),c.fill()),20,.6)
    return f
# ---- sceny pionowe
sm=lambda c,s,x,y,sz=46,col=MUT,p=1,mx=980: wj(c,s,x,y,sz,col,p,fo="Source Sans 3",b=True,mx=mx)
def tydzien(u,d,C):
    f=tlo(WARM,0); bad=C[2]
    def t(c):
        for i in range(7):
            r,k=(0,i) if i<4 else (1,i-4); x=(60+k*245) if r==0 else (182+k*245); y=560+r*330; st={0:C[0],1:C[1],4:bad}.get(i); p=eo(u,i*.05,.3+i*.05); on_=eo(u,st,st+.25) if st is not None else 0; red=i==4; jit=sin(u*46)*8*max(0,1-(u-(st or 0))/.7) if red and on_>0 else 0
            rr(c,x+jit,y,225,300,24); c.set_source_rgba(*((RED if red else GL) if on_>0 else MUT),.13*p+.80*on_); c.fill(); col=(.05,.05,.05) if on_>.5 else TXT
            tx(c,"DZIEŃ",x+112+jit,y+72,44,col,p); tx(c,str(i+1),x+112+jit,y+205,140,col,p); tx(c,"GORZEJ" if red else "SPOKÓJ",x+112+jit,y+270,48,col,on_)
        wj(c,"„UDAŁO SIĘ”",W/2,420,130,GL,eo(u,C[3],C[3]+.3)*(1-ss(u,bad-.2,bad))); wj(c,"„CO SIĘ ZE MNĄ DZIEJE?”",W/2,420,120,RED,eo(u,C[4],C[4]+.3))
    f.add(t,26,.4); return f.im
def radio(u,d,C):
    f=tlo(WARM,0); a=C[0]; v=1-ss(u,a,d-.2); X,Y=540,850
    def t(c):
        rr(c,X-390,Y-190,780,430,36); c.set_source_rgba(.07,.06,.05,1); c.fill_preserve(); c.set_source_rgba(*GL,1); c.set_line_width(8); c.stroke(); c.arc(X-190,Y+25,140,0,7); c.stroke()
        for i in range(4): c.new_path(); c.arc(X-190,Y+25,28+i*28*(1+.05*v*sin(u*30+i)),0,7); c.set_line_width(4); c.set_source_rgba(*GL,.7); c.stroke()
        an=lerp(-2.6,2.0,v)-pi/2+.3; kx,ky=X+170,Y+40; c.new_path(); c.arc(kx,ky,100,0,7); c.set_source_rgba(*GL,1); c.fill(); P(c,(.05,.05,.05),1,13); c.move_to(kx+38*cos(an),ky+38*sin(an)); c.line_to(kx+82*cos(an),ky+82*sin(an)); c.stroke(); P(c,GL,1,8); c.move_to(X+300,Y-190); c.line_to(X+390,Y-370); c.stroke()
        for i in range(12): z=i/12; rr(c,X-390+i*66,Y+300,48,36,8); c.set_source_rgba(*(GL if z<v else MUT),1 if z<v else .22); c.fill()
        for s_ in (-1,1):
            for i in range(3):
                r=60+i*60+((u*80)%60); al=v*max(0,1-r/240)
                if al>.02: P(c,TXT,al,9); (c.arc(X+s_*330,Y+20,r+60,-.5,.5) if s_>0 else c.arc(X-330,Y+20,r+60,pi-.5,pi+.5)); c.stroke()
        wj(c,"LEK NIE GAŚNIE.",W/2,350,126,TXT,eo(u,.1,.4)); wj(c,"CICHNIE.",W/2,520,170,GL,eo(u,a,a+.3))
    f.add(t,30,.45); return f.im
def slowo(u,d,C):
    f=tlo(COLD,0); a=C[0]
    def t(c):
        for i,ch in enumerate("SŁOWO"):
            q=ss(u,a+i*.15,a+.6+i*.15); x=140+i*200; font(c,"Anton",270); c.set_source_rgba(*GL,(1-q)*eo(u,.05,.3)); c.save(); c.translate(x,830-190*q); c.rotate(.5*q*(1 if i%2 else -1)); w=c.text_extents(ch)[4]; c.move_to(-w/2,0); c.show_text(ch); c.restore(); P(c,TXT,.85,10); c.move_to(x-78,890); c.line_to(x+78,890); c.stroke()
        tx(c,"?",W/2,800,280,TXT,ss(u,a+1.1,a+1.5)*(.6+.4*sin(u*7))); sm(c,"zwykłe słowo, a w głowie pusto",W/2,1060,56,TXT,eo(u,C[1],C[1]+.3))
    f.add(t,30,.5); return f.im
def zegar(u,d,C):
    f=tlo(WARM,0); a,b=C[0],C[1]; X,Y=540,640
    def t(c):
        c.arc(X,Y,300,0,7); c.set_source_rgba(.06,.05,.04,1); c.fill_preserve(); c.set_source_rgba(*GL,.9); c.set_line_width(8); c.stroke(); z=3*ss(u,a-.3,a+.6)+3*ss(u,b-.2,b+.7); an=-pi/2+z/12*2*pi
        if z>0: c.move_to(X,Y); c.arc(X,Y,272,-pi/2,an); c.close_path(); c.set_source_rgba(*GL,.30); c.fill()
        for i in range(12): q=-pi/2+i*pi/6; big=i%3==0; P(c,GL if i<=z+.01 else MUT,1,10 if big else 5); r0=238 if big else 255; c.move_to(X+r0*cos(q),Y+r0*sin(q)); c.line_to(X+278*cos(q),Y+278*sin(q)); c.stroke()
        P(c,TXT,1,12); c.move_to(X,Y); c.line_to(X+212*cos(an),Y+212*sin(an)); c.stroke(); c.arc(X,Y,17,0,7); c.set_source_rgba(*TXT,1); c.fill()
        for k,(l1,l2,ti,x) in enumerate((("3 MIESIĄCE","PAMIĘĆ",a,285),("PÓŁ ROKU","SŁOWA",b,795))): wj(c,l1,x,1120,112,TXT,eo(u,ti,ti+.3),mx=460); wj(c,l2,x,1225,84,GL,eo(u,ti+.2,ti+.5))
        sm(c,"to mój zegar, Twój może chodzić inaczej",W/2,270,48,MUT,eo(u,C[2],C[2]+.3))
    f.add(t,30,.45); return f.im
def lata(u,d,C):
    f=tlo(COLD,0); a=C[0]
    def t(c):
        n=int(19*ss(u,a,a+.9)); tx(c,f"{max(n,1)}",W/2,900,620,GL,eo(u,a-.1,a+.1)); tx(c,"LAT",W/2,1110,190,TXT,eo(u,a+.5,a+.8)); sm(c,"na tabletkach nasennych",W/2,1210,54,MUT,eo(u,a+.5,a+.8))
    f.add(t,30,.45); return f.im
def noc(u,d,C):
    f=tlo(COLD,0)
    def hyp(c,y,deep,wk,col,T):
        seq=[(.05,0),(.09,1),(deep,2),(.07,1),(.05,.5),(.10,1),(deep*.8,2),(.09,1),(wk,0),(.10,1),(deep*.45,2),(.12,1),(wk,0)]; s=sum(q for q,_ in seq); X=80
        for q,l in seq:
            nx=X+q/s*920
            if l==2 and X<80+920*T: rr(c,X,y+2*95-12,min(nx,80+920*T)-X,64,10); c.set_source_rgba(*col,.85); c.fill()
            X=nx
        P(c,col,1,9); X=80; c.move_to(X,y)
        for q,l in seq:
            nx=min(X+q/s*920,80+920*T)
            if X>=80+920*T: break
            c.line_to(X,y+l*95); c.line_to(nx,y+l*95); X=X+q/s*920
        c.stroke()
    def t(c):
        tx(c,"Z TABLETKĄ",W/2,360,76,MUT,eo(u,0,.3)); hyp(c,420,.05,.05,MUT,ss(u,0,.9)); q=C[0]; tx(c,"PO ODSTAWIENIU",W/2,810,76,TXT,eo(u,q,q+.3))
        if u>q: hyp(c,870,.15,.05,GL,ss(u,q,q+1.6))
        wj(c,"WIĘCEJ SNU GŁĘBOKIEGO",W/2,1250,100,GL,eo(u,C[1],C[1]+.3))
    f.add(t,26,.4); return f.im
F='F'
R_={
'y1':([(374.1,408.5),(426.55,432.9),(433.6,437.35)],["BYŁEM JUŻ WOLNY OD TABLETEK","I WTEDY SIĘ ZŁAMAŁEM"],[(0,F)]),
'y2':([(139.0,156.2),(170.95,179.6),(193.5,201.2)],["PIERWSZE DNI: SPOKÓJ","A PIĄTEGO DNIA PANIKA?"],[(0,F),(142.6,tydzien,143.86,145.38,149.4,147.5,154.7),(170.95,radio,174.4),(193.5,F)]),
'y3':([(261.85,304.9)],["KIEDY WRACA PAMIĘĆ","PO ODSTAWIENIU TABLETEK?"],[(0,F),(282.3,slowo,284.8,286.4),(290.0,F),(295.6,zegar,295.85,297.35,299.4)]),
'y4':([(330.3,358.0)],["19 LAT NA TABLETKACH NA SEN","CO BYŁO PO ODSTAWIENIU?"],[(0,F),(334.05,lata,334.95),(338.8,noc,339.0,341.6),(344.5,F)]),
}
DEP={'y1':[(389.4,390.5,"JEDNA|TABLETKA",TXT),(396.9,398.2,"PAMIĘĆ",GL),(403.25,404.5,"ZNOWU|BRANIE",RED),(404.6,405.9,"ZNOWU|LICZENIE",RED),(406.0,408.4,"CAŁA GŁOWA|ZAJĘTA",RED),(431.9,432.85,"NIE|PRZEPADŁO",GL),(433.75,437.3,"POWIEDZ|LEKARZOWI",GL)],
'y2':[(198.0,201.1,"RADIO|UCICHŁO",GL)],'y3':[(273.3,274.2,"SKUPIENIE",TXT),(274.25,277.9,"PAMIĘĆ",GL),(292.1,295.5,"SŁOWA|WRÓCIŁY",GL)],'y4':[(345.0,348.9,"LEPIEJ|Z CZASEM",GL),(351.2,355.4,"ŹLE ŚPISZ?|NIE DOWÓD",TXT),(355.7,358,"SZÓSTY|TYDZIEŃ",GL)]}
ZAK,HOOK,PLAN=R_[NM]
def segm():
    o=[]
    for A,B in ZAK:
        i=int(A*100); s=i; e=int(B*100)
        while i<e:
            if not on[i]:
                j=i
                while j<e and not on[j]: j+=1
                if j-i>=34:
                    k=.13; o.append((s/100,i/100+k)); s=j-10
                i=j
            else: i+=1
        o.append((s/100,e/100))
    return [(round(a*FPS)/FPS,round(b*FPS)/FPS) for a,b in o if b-a>.12]
SG=segm(); MP=[];q=0.
for a,b in SG: MP.append((a,b,q)); q+=b-a
END=round(q*FPS)/FPS; DUR=END
def m(t):
    if t==0: return 0.
    for a,b,q in MP:
        if t<a: return q
        if t<=b: return q+t-a
    return END+50 if t>800 else END
PL_=[(m(p[0]),p[1],[m(x) for x in p[2:]]) for p in PLAN]; CUTS=[p[0] for p in PL_][1:]
if not os.path.exists(f'{NM}-czysty.mov'):
    fc="".join(f"[{i}:v]fps=30,setsar=1[v{i}];[{i}:a]highpass=f=70,volume=9dB,afade=t=in:d=0.008,afade=t=out:st={b-a-.008:.3f}:d=0.008[a{i}];" for i,(a,b) in enumerate(SG))
    fc+="".join(f"[v{i}][a{i}]" for i in range(len(SG)))+f"concat=n={len(SG)}:v=1:a=1[v][a];[a]acompressor=threshold=-24dB:ratio=2.2:attack=12:release=180,loudnorm=I=-14:TP=-1.5:LRA=9[al];[v]hqdn3d=1.2:1:3:3[vv]"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*sum([["-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i","film.mp4"] for a,b in SG],[]),"-filter_complex",fc,"-map","[vv]","-map","[al]","-c:v","libx264","-preset","veryfast","-crf","14","-g","15","-c:a","pcm_s16le","-ar","48000",f"{NM}-czysty.mov"],check=True)
T=Twarz(NM)
_k=open('kam.py').read().replace("W,H=1920,1080","W,H=1080,1920").replace("(('C',960),('R',1370),('L',560))","(('C',540),)").replace("rad(cx,430,900","rad(cx,820,1050").replace("H-H*s","H-1080*s"); KV={}; exec(_k,KV)
def maski():
    import onnxruntime as o; so=o.SessionOptions(); so.intra_op_num_threads=2; S=o.InferenceSession('rvm.onnx',so); r=[np.zeros((1,1,1,1),np.float32)]*4; M=np.memmap(f'{NM}.msk',np.uint8,'w+',shape=(T.n,540,960)); hd=np.zeros((T.n,2)); last=None
    for i in range(T.n):
        t=i/FPS; k=max(j for j,p in enumerate(PL_) if p[0]<=t+1e-6); nx=PL_[k+1][0] if k+1<len(PL_) else 1e9
        if PL_[k][1]!=F and nx-t>.4: continue
        x=cv2.resize(T.get(i),(960,540),interpolation=cv2.INTER_AREA)[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255
        _,a,*r=S.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.5],np.float32)}); M[i]=(a[0,0]*255).round().astype(np.uint8)
        q=M[i][:,180:780]>128; y=np.nonzero(q.sum(1)>24)[0]
        if len(y): last=((np.nonzero(q[y[0]:y[0]+70])[1].mean()+180)*2,y[0]*2+150)
        hd[i]=last or (980,450)
    ok=hd[:,0]>0; ix=np.arange(T.n); g=np.exp(-.5*(np.arange(-90,91)/34.)**2); g/=g.sum(); hd=np.stack([np.convolve(np.pad(np.interp(ix,ix[ok],hd[ok,j]),90,mode='edge'),g,'valid') for j in (0,1)],1); np.save(f'{NM}-hd.npy',hd); M.flush()
if not os.path.exists(f'{NM}-hd.npy'): maski()
MK=np.memmap(f'{NM}.msk',np.uint8,'r',shape=(T.n,540,960)); HD=np.load(f'{NM}-hd.npy')
# napisy ze slow
SL=[]
for a,b,w in WD:
    if any(A-.35<=a<B-.05 for A,B in ZAK):
        t=m(a); 
        for x,y,q in MP:
            if x-.35<a<x: t=q
        w=POP.get(w,w)
        if w in '–-': continue
        if w=='by' and SL and SL[-1][1]=='jak': SL[-1]=(SL[-1][0],'jakby',SL[-1][2]); continue
        SL.append((t,w,a))
CAP=[];g=[]
KROT={'się','na','w','z','i','a','to','do','co','że','jak','o','po','za','ta','te','nie','ona','jest'}
for i,(t,w,a) in enumerate(SL):
    g.append((w,t)); nx=len(" ".join(x for x,_ in g))+1+(len(SL[i+1][1]) if i+1<len(SL) else 99)
    if w[-1] in '.,?!:' or len(g)==4 or nx>18 or (i+1<len(SL) and SL[i+1][0]-t>.9):
        ws=[(x.strip('.,:„”').upper(),y) for x,y in g]; hi=max(ws,key=lambda z:(z[0].lower() not in KROT,len(z[0])))[0]; CAP.append((g[0][1]-.04,ws,hi)); g=[]
CAP=[(max(a,0),b,c) for a,b,c in CAP]
from svet import Svet; SV=Svet()
def marek(t,i,k,t0,t1):
    ii=min(i,T.n-1); seg_=max(j for j,x in enumerate(MP) if x[2]<=t+1e-6); z=(1.72 if seg_%4<2 else 1.98)+.05*(t%8)/8; mood=(ss(t,.0,.5) if NM=='y1' else 0)*(1-ss(t,m(431.6),m(431.9)) if NM=='y1' else 1); dep=None; cm=.25
    H_=(t<2.6)
    def dr(c):
        if H_:
            for j_,l in enumerate(HOOK): wj(c,l,W/2,330+j_*150,140,TXT if j_==0 else (RED if NM in('y1','y2') else GL),1 if t0==0 else 0,mx=990)
        for a,b,s_,col in DEP[NM]:
            A,B=m(a),m(b)
            if A-.05<=t<B:
                L=s_.split('|'); e=min(1,(t-A+.05)/.12)*(1-ss(t,B-.18,B)); q=1+(1-cl((t-A+.05)/.3))**3*.2
                for j_,l in enumerate(L): c.save(); Y=(470 if len(L)==1 else 330+j_*225); c.translate(W/2,Y-70); c.scale(q,q); c.translate(-W/2,-(Y-70)); tx(c,l,W/2,Y,260 if len(L)==1 else 220,col if j_==len(L)-1 else TXT,e,mx=1000); c.restore()
    akt=H_ or any(m(a)-.05<=t<m(b) for a,b,_,_ in DEP[NM])
    if akt:
        cm=.6
        def dep(im): f=Fr(im); f.add(dr,28,.35); return f.im
    cx,cy=HD[ii]; f_=T.get(ii); mk_=np.array(MK[ii]); return KV['komp'](f_,mk_,z,cx,cy,540,880,ciem=cm,dep=dep,mood=mood,sw=SV(f_,mk_))
def frame(i):
    t=i/FPS
    if t>=END: return PL.plansza('XA',t-END,i)
    k=max(j for j,p in enumerate(PL_) if p[0]<=t+1e-6); t0,s,C=PL_[k]; t1=PL_[k+1][0] if k+1<len(PL_) else END
    im=marek(t,i,k//2,t0,t1) if s==F else s(t-t0,t1-t0,[x-t0 for x in C]); im=ruch(im,t,CUTS); f=Fr(im)
    def d(c):
        napis(c,t,CAP,1420)
        if s!=F or not any(m(a)-.05<=t<m(b) for a,b,_,_ in DEP[NM]): font(c,"Source Sans 3",34,True); c.set_source_rgba(1,1,1,.75); text(c,"KTO TY JESTEŚ?",W/2,150,3)
        rr(c,W/2-390,1560,780,64,14); c.set_source_rgba(.03,.03,.03,.72); c.fill(); tx(c,"Nie odstawiaj leków sam. Zawsze z lekarzem.",W/2,1604,38,TXT,.95,fo="Source Sans 3",b=True)
    f.over(d); return koniec(f.im,i)
DUR=END+3.0
if __name__=='__main__':
    if ARG[0]=='still':
        ts=[float(a) for a in ARG[1:]] or [.3]+[p[0]+(PL_[j+1][0] if j+1<len(PL_) else END)*0+max(.5,((PL_[j+1][0] if j+1<len(PL_) else END)-p[0])*.88) for j,p in enumerate(PL_)]+[END+1.5]
        print(NM,'dl',round(DUR,1),[round(p[0],1) for p in PL_]); print([ " ".join(x for x,_ in c[1]) for c in CAP])
        L=[cv2.resize(frame(int(a*FPS)),(360,640),interpolation=cv2.INTER_AREA) for a in ts]
        while len(L)%8: L.append(L[0]*0)
        cv2.imwrite(f'ark-{NM}.jpg',cv2.vconcat([cv2.hconcat(L[k:k+8]) for k in range(0,len(L),8)]))
    elif ARG[0]=='czesc': czesc(NM,frame,*map(int,ARG[1:4]))
    else:
        w=szum(.38,500,5000,.075); ef=[(c-.16,w) for c in CUTS+[END]]+[(x,pyk(.045,950)) for p in PL_ if p[1]!=F for x in p[2] if x<END]
        dzwiek(NM,DUR,ef); render(NM,frame,DUR)
