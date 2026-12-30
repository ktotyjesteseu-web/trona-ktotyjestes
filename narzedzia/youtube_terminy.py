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
g=os.environ.get("GODZINA","").strip()   # np. 15:00 – przestawia WSZYSTKIE zaplanowane filmy na tę godzinę (czas polski), dzień bez zmian
if g:
    import datetime, zoneinfo
    Z=zoneinfo.ZoneInfo("Europe/Warsaw"); h,m=map(int,g.split(":"))
    for v in czytaj():
        s=v["status"]
        if s["privacyStatus"]!="private" or not s.get("publishAt") or v["id"] in zd: continue
        a=datetime.datetime.fromisoformat(s["publishAt"].replace("Z","+00:00")).astimezone(Z); b=a.replace(hour=h,minute=m,second=0)
        if a==b or b<datetime.datetime.now(Z)+datetime.timedelta(minutes=15): continue
        n={k:s[k] for k in ("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids","containsSyntheticMedia") if k in s}
        n.update(privacyStatus="private",publishAt=b.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        y.req(API+"videos?part=status",json.dumps({"id":v["id"],"status":n}).encode(),t,"PUT"); print("ZMIANA GODZINY",v["id"],b)
pr=dict(x.split("=") for x in os.environ.get("PRZESTAW","").replace(" ","").split(",") if "=" in x)   # id=2026-12-30T15:00 (czas polski)
if pr:
    import datetime, zoneinfo
    Z=zoneinfo.ZoneInfo("Europe/Warsaw")
    for v in czytaj():
        s=v["status"]
        if v["id"] not in pr: continue
        b=datetime.datetime.fromisoformat(pr[v["id"]]).replace(tzinfo=Z)
        if s["privacyStatus"]!="private" or not s.get("publishAt") or b<datetime.datetime.now(Z)+datetime.timedelta(minutes=15): print("POMIJAM",v["id"]); continue
        n={k:s[k] for k in ("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids","containsSyntheticMedia") if k in s}
        n.update(privacyStatus="private",publishAt=b.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        y.req(API+"videos?part=status",json.dumps({"id":v["id"],"status":n}).encode(),t,"PUT"); print("PRZESTAWIONY",v["id"],b)
for v in sorted(czytaj(),key=lambda v:v["status"].get("publishAt") or ""):
    if v["status"].get("publishAt"): print("PLAN",v["status"]["publishAt"],v["id"],v["contentDetails"]["duration"],len(",".join(v["snippet"].get("tags",[]))),"zn. tagów |",v["snippet"]["title"])
