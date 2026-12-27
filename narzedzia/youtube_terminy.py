"""Lista zaplanowanych filmów (termin, tagi) i zdejmowanie terminu: ZDEJMIJ=id,id (film zostaje PRYWATNY, nic nie jest kasowane).
Bez kredytów vidIQ. Zdejmuje tylko filmy, które są prywatne i mają termin w przyszłości."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
API=y.API; t=y.access_token()
kan=y.req(API+"channels?part=contentDetails&mine=true",token=t)["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids=[i["contentDetails"]["videoId"] for i in y.req(API+f"playlistItems?part=contentDetails&maxResults=50&playlistId={kan}",token=t)["items"]]
zd=[x for x in os.environ.get("ZDEJMIJ","").replace(" ","").split(",") if x]
def czytaj(): return y.req(API+"videos?part=snippet,status,contentDetails&id="+",".join(dict.fromkeys(ids+zd)),token=t)["items"] if len(set(ids+zd))<=50 else sum((y.req(API+"videos?part=snippet,status,contentDetails&id="+",".join(p),token=t)["items"] for p in [list(dict.fromkeys(ids+zd))[k:k+50] for k in range(0,len(set(ids+zd)),50)]),[])
for v in czytaj():
    if v["id"] in zd:
        s=v["status"]
        if s["privacyStatus"]!="private" or not s.get("publishAt"): print("POMIJAM",v["id"],s["privacyStatus"],s.get("publishAt")); continue
        n={k:s[k] for k in ("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids","containsSyntheticMedia") if k in s}; n["privacyStatus"]="private"
        y.req(API+"videos?part=status",json.dumps({"id":v["id"],"status":n}).encode(),t,"PUT"); print("ZDJĘTY TERMIN",v["id"],v["snippet"]["title"])
for v in sorted(czytaj(),key=lambda v:v["status"].get("publishAt") or ""):
    if v["status"].get("publishAt"): print("PLAN",v["status"]["publishAt"],v["id"],v["contentDetails"]["duration"],len(",".join(v["snippet"].get("tags",[]))),"zn. tagów |",v["snippet"]["title"])
