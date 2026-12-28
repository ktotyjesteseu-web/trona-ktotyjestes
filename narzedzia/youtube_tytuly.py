"""Zmiana tytułów wg tytuly_zmiana.json (id: stary, nowy). Opis, tagi i reszta bez zmian. Zmienia tylko, gdy obecny tytuł = stary."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
API=y.API; t=y.access_token(); Z=json.load(open("tytuly_zmiana.json"))
def czytaj(): return {v["id"]:v["snippet"] for v in y.req(API+"videos?part=snippet&id="+",".join(Z),token=t)["items"]}
przed=czytaj()
for i,z in Z.items():
    s=przed[i]
    if s["title"]!=z["stary"]: print("POMIJAM",i,"|",s["title"]); continue
    n={k:s[k] for k in ("title","description","tags","categoryId","defaultLanguage","defaultAudioLanguage") if k in s}; n["title"]=z["nowy"]
    y.req(API+"videos?part=snippet",json.dumps({"id":i,"snippet":n}).encode(),t,"PUT"); print("ZMIENIONY",i)
time.sleep(8)
for i,s in czytaj().items(): print("TERAZ",i,"|",s["title"],"| opis bez zmian:",s["description"]==przed[i]["description"],"| tagi bez zmian:",s.get("tags")==przed[i].get("tags"))
