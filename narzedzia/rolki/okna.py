"""Transkrypcja tylko okien wokół klipów (szybciej niż cały odcinek).
Pozycję szacuje z tekstu transkrypcji YouTube (transkrypcje/<FILM>.json, pole text/transkrypcja)."""
import json, os, re, subprocess, sys, unicodedata, difflib
PLIK=os.environ["PLIK"]; FILM=os.environ["FILM"]
def norm(t):
    t=unicodedata.normalize("NFKD",t.lower()); t="".join(c for c in t if not unicodedata.combining(c)).replace("ł","l")
    return re.sub(r"[^a-z0-9 ]"," ",t)
tekst=open(f"transkrypcje/{FILM}.txt").read()
W=norm(tekst).split()
dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",PLIK]).strip())
def poz(fr):
    f=norm(fr).split(); n=len(f); best=(0,0)
    for i in range(len(W)-n):
        r=difflib.SequenceMatcher(None," ".join(W[i:i+n])," ".join(f)).ratio()
        if r>best[0]: best=(r,i)
    return best[1]/len(W)*dur
okna=[]
for k in json.load(open("rolki/klipy.json")):
    if k["film"]!=FILM: continue
    a,b=poz(k["od"]),poz(k["do"]); okna.append([max(a-75,0),min(b+75,dur)])
okna.sort(); m=[]
for o in okna:
    if m and o[0]<=m[-1][1]: m[-1][1]=max(m[-1][1],o[1])
    else: m.append(o)
print("okna",[(round(a),round(b)) for a,b in m],"z",round(dur))
from faster_whisper import WhisperModel
import numpy as np
mod=WhisperModel(os.environ.get("MODEL","medium"),device="cpu",compute_type="int8",cpu_threads=2)
slowa=[]
for a,b in m:
    raw=subprocess.check_output(["ffmpeg","-loglevel","error","-ss",str(a),"-t",str(b-a),"-i",PLIK,"-ac","1","-ar","16000","-f","f32le","-"])
    segs,_=mod.transcribe(np.frombuffer(raw,dtype=np.float32),language="pl",word_timestamps=True,vad_filter=True,beam_size=1)
    slowa+=[{"w":w.word.strip(),"s":round(w.start+a,2),"e":round(w.end+a,2)} for s in segs for w in s.words]
os.makedirs("wynik",exist_ok=True)
json.dump(slowa,open(f"wynik/slowa_{FILM}.json","w"),ensure_ascii=False)
print("słów",len(slowa))
