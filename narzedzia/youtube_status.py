"""ID=film; PUBLICZNY=1 -> ustawia publiczny; PLAYLISTY=nazwa|nazwa -> dodaje; drukuje stan."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
API=y.API; t=y.access_token(); i=os.environ["ID"]
g=lambda: y.req(API+"videos?part=snippet,status,processingDetails,contentDetails&id="+i,token=t)["items"][0]
v=g()
for _ in range(int(os.environ.get("CZEKAJ") or 0)):
    if v["processingDetails"]["processingStatus"]=="succeeded": break
    time.sleep(20); v=g()
pl=[p for p in (os.environ.get("PLAYLISTY") or "").split("|") if p]
if pl:
    M={p["snippet"]["title"].strip():p["id"] for p in y.req(API+"playlists?part=snippet&mine=true&maxResults=50",token=t)["items"]}
    for p in pl:
        k=[x for x in M if x.lower().startswith(p.lower())]
        if not k: print("BRAK PLAYLISTY",p,"|",list(M)); continue
        if y.req(API+f"playlistItems?part=id&playlistId={M[k[0]]}&videoId={i}",token=t)["items"]: print("JUZ JEST",k[0]); continue
        y.req(API+"playlistItems?part=snippet",json.dumps({"snippet":{"playlistId":M[k[0]],"position":0,"resourceId":{"kind":"youtube#video","videoId":i}}}).encode() ,t); print("PLAYLISTA",k[0])
if os.environ.get("PUBLICZNY")=="1":
    s=v["status"]; n={k:s[k] for k in ("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids","containsSyntheticMedia") if k in s}; n["privacyStatus"]="public"
    y.req(API+"videos?part=status",json.dumps({"id":i,"status":n}).encode(),t,"PUT"); time.sleep(6); v=g()
print("STAN",v["status"],v["processingDetails"].get("processingStatus"),v["contentDetails"].get("definition"),v["contentDetails"].get("duration"),len(",".join(v["snippet"].get("tags",[]))),v["snippet"]["title"])
