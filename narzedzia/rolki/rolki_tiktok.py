import json,re,subprocess,sys,difflib,unicodedata,numpy as np
from PIL import Image,ImageDraw,ImageFont
SW="/home/claude/S3PJThI1_3I.mp4"; SY="/home/claude/sylwester/Sylwester bez alkoholu - gotowy.mp4"
A="/home/claude/fonty/Anton-Regular.ttf"; S="/home/claude/fonty/SourceSans3.ttf"
K=[
("halt",SY,[(439.2,458.7)],"4 rzeczy, które budzą głód alkoholu","Sprawdź, czego ci brakuje. Jest takie proste słowo: HALT. Po angielsku znaczy to stop. Ale to skrót od hungry, angry, lonely, tired. Czyli czy jestem głodny, zły, samotny czy zmęczony."),
("potkniecie",SY,[(605.2,614.2),(619.3,627.3)],"Napiłeś się? Jeszcze nic nie przepadło","Jeśli jednak się napijesz, nie przekreślaj wszystkiego. Najgroźniejsza jest wtedy myśl: i tak już wszystko zepsułem, mogę pić dalej. Ta myśl zmienia jedno potknięcie w powrót do picia przez tygodnie. Dlatego zatrzymaj się teraz, nie od poniedziałku."),
("postanowienie",SY,[(670.8,692.6)],"„Rzucam picie” to jeszcze nie plan","Bo wiele osób zapisuje: rzucam picie, a po dwóch tygodniach wraca do starego. Dlaczego? Bo postanowienie to nie jest plan. Zamiast wielkiego „od dziś do końca życia” spróbuj tak. Wyznacz konkretny czas na start. Na przykład 30 dni. Zapisz, po co to robisz. Twoje własne powody, nie cudze."),
("rodzina",SW,[(566.6,580.8),(590.3,598.6),(601.5,607.6)],"Ty się zmieniasz. Rodzina tego nie widzi","I nawet jeśli ty się zmieniasz, to rodzina często jeszcze tego nie widzi. Jeszcze ty jesteś tym starym tobą. No i wracają etykietki. No przecież ty zawsze zawalałeś, zawalałaś. Ten, który zawsze zawalał. Ta, której nie można ufać."),
("wstyd",SW,[(661.3,675.5),(696.6,709.7)],"Nie mów tego osobie, która pije","Jakbyś miał problem, to byś przestał pić. To boli. To naprawdę boli i uruchamia też głody. Uzależnienie żywi się wstydem. Im bardziej się wstydzimy, tym więcej wraca do nas tych myśli, tych starych odczuć."),
("samotnosc",SW,[(824.2,849.9)],"„Oni mogą pić. Czemu ja nie?”","Oni mogą, czemu ja nie? I to jest bardzo, bardzo niebezpieczna myśl, bo prowadzi do takiej samotności w tłumie. A samotność to również konkretny trigger do uzależnienia, bo można być wśród ludzi i czuć się samotnym. I chyba każda osoba uzależniona może coś na ten temat powiedzieć."),
("zapozno",SW,[(971.5,1009.6)],"Myślisz, że już za późno na zmianę?","I pojawia się myśl: już za późno na zmiany i tak nic z tego nie będzie. A ta beznadzieja to tylko paliwo dla nałogu. Można zawsze zacząć od nowa. Zawsze można zacząć trzeźwieć. Zawsze jest na to dobry moment, na to, żeby swoje życie zacząć odmieniać."),
("nuda",SW,[(1055.7,1073.8)],"Nudzisz się? Uważaj na tę myśl","Uzależnienie bardzo lubi nudę. Nuda to jeden z największych triggerów dla osób uzależnionych. I wtedy pojawia się coś takiego, taka myśl: skoro nic się nie dzieje, to przynajmniej coś poczuję."),
("kontrola",SW,[(1159.05,1160.4),(1160.5,1183.4)],"Myślisz „teraz dam radę”? Uważaj","Teraz dam radę. To jest bardzo silny mechanizm zakorzeniony w uzależnionym umyśle. To te myśli: przecież tyle wytrzymałem, przecież już jestem ponad tym. Jedno piwo to nie problem. Nie jestem jak inni."),
("chcesz",SW,[(1381.9,1387.6),(1391.4,1410.4)],"Nie chodzi o to, czy wypijesz","Tutaj nie chodzi o to, czy wypijesz, ale o to, czy chcesz wypić. I to nie znaczy, że jesteś słaby czy słaba. To znaczy, że mierzysz się z czymś ogromnym, co wiele osób po prostu przerasta."),
("wstac",SW,[(1566.4,1572.4),(1577.3,1598.7)],"Potknąłeś się? Obejrzyj do końca","A jeśli potkniesz się, to zawsze możesz wstać. Jeśli zaczynasz trzeźwieć, to nie jesteś sam, nie jesteś sama. Jeśli jesteś w drodze do trzeźwości, to idź nią dalej, bo to dobra droga."),
]
def norm(t):
    t=unicodedata.normalize("NFKD",t.lower());t="".join(c for c in t if not unicodedata.combining(c)).replace("ł","l");return re.sub(r"[^a-z0-9]","",t)
def seg(f,a,b):
    raw=subprocess.check_output(["ffmpeg","-loglevel","error","-ss",str(a),"-t",str(b-a),"-i",f,"-ac","1","-ar","16000","-f","f32le","-"])
    x=np.frombuffer(raw,np.float32);h=160;n=len(x)//h
    db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7)
    db=np.convolve(db,np.ones(5)/5,"same");lo,hi=np.percentile(db,10),np.percentile(db,95);th=lo+(hi-lo)*0.33
    v=db>th;out=[];i=0
    while i<n:
        if v[i]:
            j=i
            while j<n and v[j]: j+=1
            out.append([i,j]);i=j
        else:i+=1
    out=[o for o in out if o[1]-o[0]>=6]
    m=[]
    for o in out:
        s,e=max(o[0]-10,0),min(o[1]+16,n)
        if m and s-m[-1][1]<14:m[-1][1]=e
        else:m.append([s,e])
    return [(a+s/100,a+e/100) for s,e in m]
def wrap(d,t,f,mw):
    L=[];c=""
    for w in t.split():
        q=(c+" "+w).strip()
        if d.textlength(q,font=f)<=mw:c=q
        else:L.append(c);c=w
    return L+[c]
from faster_whisper import WhisperModel
M=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
def tc(t):return f"0:{int(t//60):02d}:{t%60:05.2f}"
only=sys.argv[1:]
for nm,f,R,hak,txt in K:
    if only and nm not in only: continue
    segs=[s for a,b in R for s in seg(f,a,b)]
    if f==SW: cr=[(576,720,477,0),(530,662,500,20)]
    else: cr=[(864,1080,508,0),(794,992,543,24)]
    fc="";n=len(segs);z=0;last=0;tot=0;inp=[]
    for i,(a,b) in enumerate(segs):
        if tot-last>3.0 and i: z^=1;last=tot
        w,h,x,y=cr[z];tot+=b-a
        inp+=["-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i",f]
        fc+=f"[{i}:v]crop={w}:{h}:{x}:{y},scale=1080:1350:flags=lanczos,setsar=1,fps=30[v{i}];[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={max(b-a-0.012,0):.3f}:d=0.012[a{i}];"
    fc+="".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a];[a]loudnorm=I=-14:TP=-1.5:LRA=9[al]"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*inp,"-filter_complex",fc,"-map","[v]","-map","[al]","-c:v","libx264","-preset","ultrafast","-crf","12","-c:a","aac","-b:a","192k","-ar","48000",f"tmp.mp4"],check=True)
    raw=subprocess.check_output(["ffmpeg","-loglevel","error","-i","tmp.mp4","-ac","1","-ar","16000","-f","f32le","-"])
    W=[];na=[norm(c) for c in txt.split()]
    for kw in ({},{"condition_on_previous_text":False,"temperature":0.0,"beam_size":1},{"initial_prompt":txt}):
        sg,_=M.transcribe(np.frombuffer(raw,np.float32),language="pl",word_timestamps=True,**{"beam_size":5,**kw})
        w2=[(w.word.strip(),w.start,w.end) for s in sg for w in s.words]
        sc=lambda w:sum(x.size for x in difflib.SequenceMatcher(None,na,[norm(q[0]) for q in w],autojunk=False).get_matching_blocks())
        if sc(w2)>sc(W):W=w2
        if sc(W)>=0.85*len(na):break
    dur=len(raw)/4/16000
    C=txt.split();a=[norm(c) for c in C];b=[norm(w[0]) for w in W]
    T=[None]*len(C)
    for bl in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for q in range(bl.size):T[bl.a+q]=(W[bl.b+q][1],W[bl.b+q][2])
    ok=sum(t is not None for t in T)
    i=0
    while i<len(T):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None:j+=1
            s=T[i-1][1] if i else 0;e=T[j][0] if j<len(T) else dur
            for q in range(i,j):T[q]=(s+(e-s)*(q-i)/(j-i),s+(e-s)*(q-i+1)/(j-i))
            i=j
        else:i+=1
    G=[];g=[]
    for q,c in enumerate(C):
        g.append(q)
        if len(g)==3 or re.search(r"[.,?!:]$",c) or len(" ".join(C[k] for k in g))>17:G.append(g);g=[]
    if g:G.append(g)
    ass=open("n.ass","w");ass.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: N,Anton,104,&H00FFFFFF,&H00FFFFFF,&H000B0B0B,&H00000000,0,0,0,0,100,100,1,0,1,8,0,2,60,60,480,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    for gi,g in enumerate(G):
        end=T[G[gi+1][0]][0] if gi+1<len(G) else dur
        for qi,q in enumerate(g):
            s=T[q][0] if (qi or gi) else 0;e=T[g[qi+1]][0] if qi+1<len(g) else end
            if e-s<0.02: continue
            t=" ".join((r"{\c&H29C6FF&}"+C[k].upper()+r"{\c&HFFFFFF&}") if k==q else C[k].upper() for k in g).replace(",","").replace(".","").replace(":","").replace("„","").replace("”","")
            ass.write(f"Dialogue: 0,{tc(s)},{tc(e)},N,,0,0,0,,{t}\n")
    ass.close()
    im=Image.new("RGBA",(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);fo=ImageFont.truetype(A,96);L=wrap(d,hak.upper(),fo,900);y=150
    for l in L:
        tw=d.textlength(l,font=fo);d.rectangle(((1080-tw)/2-24,y-4,(1080+tw)/2+24,y+124),fill=(11,11,11,255));d.text((540,y),l,font=fo,fill="#ffc629",anchor="ma");y+=126
    fs=ImageFont.truetype(S,42)
    try:fs.set_variation_by_axes([600])
    except Exception:pass
    d.text((540,1690),"KTO TY JESTEŚ?  ·  ktotyjestes.eu",font=fs,fill=(255,255,255,235),anchor="ma");im.save("o.png")
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i","tmp.mp4","-i","o.png","-filter_complex","[0:v]pad=1080:1920:0:290:color=0x0b0b0b[p];[p][1:v]overlay=0:0[q];[q]ass=n.ass:fontsdir=/home/claude/fonty,format=yuv420p[v]","-map","[v]","-map","0:a","-c:v","libx264","-preset","medium","-crf","20","-c:a","aac","-b:a","160k","-movflags","+faststart",f"out/{nm}.mp4"],check=True)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(dur*0.45),"-i",f"out/{nm}.mp4","-frames:v","1","-vf","scale=300:-2",f"out/{nm}.jpg"],check=True)
    print(nm,f"{dur:.1f}s z {sum(b-a for a,b in R):.0f}s, słowa {ok}/{len(C)}, linie {len(L)} |"," ".join(w[0] for w in W),flush=True)
