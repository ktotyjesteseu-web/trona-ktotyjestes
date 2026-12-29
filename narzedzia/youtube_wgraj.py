"""Wgranie filmu na YouTube przez API: URL (env) -> prywatny; opis, tagi, miniatura z plany/. Potem proba ustawienia PUBLIC=1."""
import json, os, sys, time, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
API=y.API; t=y.access_token(); f="film.mp4"; n=os.path.getsize(f); d=json.load(open(os.environ["DANE"]))
if isinstance(d,list): d=[x for x in d if x["id"]==os.environ["ID"]][0]   # lista rolek: wybierz po id
opis=d["opis_yt"] if "opis_yt" in d else open(d["opis"]).read(); tagi=(d["tagi"] if "," in d["tagi"] else open(d["tagi"]).read()).strip().split(",")
b={"snippet":{"title":d["tytul"],"description":opis,"tags":tagi,"categoryId":"27","defaultLanguage":"pl","defaultAudioLanguage":"pl"},"status":{"privacyStatus":"private","selfDeclaredMadeForKids":False,"containsSyntheticMedia":False,"embeddable":True}}
if os.environ.get("TERMIN")=="1":   # publikacja w terminie z pola "kiedy"
    import datetime; b["status"]["publishAt"]=datetime.datetime.fromisoformat(d["kiedy"]).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
r=urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",json.dumps(b).encode(),{"Authorization":"Bearer "+t,"Content-Type":"application/json; charset=UTF-8","X-Upload-Content-Length":str(n),"X-Upload-Content-Type":"video/mp4"})
try: u=urllib.request.urlopen(r).headers["Location"]
except urllib.error.HTTPError as e: print("BLAD START",e.code,e.read().decode()[:600]); sys.exit(1)
K=64*1024*1024; o=0; v=None
with open(f,"rb") as h:
    while o<n:
        h.seek(o); c=h.read(K)
        q=urllib.request.Request(u,c,{"Authorization":"Bearer "+t,"Content-Range":f"bytes {o}-{o+len(c)-1}/{n}"},method="PUT")
        try: v=json.load(urllib.request.urlopen(q)); o=n
        except urllib.error.HTTPError as e:
            if e.code==308: o=int((e.headers.get("Range") or "bytes=0--1").split("-")[-1])+1 if e.headers.get("Range") else o
            elif e.code>=500: time.sleep(5)
            else: print("BLAD",e.code,e.read().decode()[:600]); sys.exit(1)
i=v["id"]; print("WGRANY",i,v["status"])
if d.get("miniatura"):
    q=urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId="+i,open(d["miniatura"],"rb").read(),{"Authorization":"Bearer "+t,"Content-Type":"image/jpeg"})
    try: urllib.request.urlopen(q); print("MINIATURA OK")
    except urllib.error.HTTPError as e: print("MINIATURA BLAD",e.code,e.read().decode()[:300])
