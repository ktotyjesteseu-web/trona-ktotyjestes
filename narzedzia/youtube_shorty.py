"""Shorty na YouTube: tagi dla konkretnych filmów (shorty_tagi.json) i JEDNA playlista „Shorts”
(decyzja Marka 26.12.2026: wszystkie Shorty tylko w playliście Shorts). DRY=1 = tylko podgląd.
Zapisuje raport w statystyki/shorty_playlisty.json."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
DRY = os.environ.get("DRY", "1") == "1"
API = y.API
t = y.access_token()
def strony(sciezka):
    tok = ""
    while True:
        d = y.req(API + sciezka + ("&pageToken=" + tok if tok else ""), token=t)
        yield from d.get("items", [])
        tok = d.get("nextPageToken")
        if not tok: return
kan = y.req(API + "channels?part=contentDetails&mine=true", token=t)["items"][0]
upl = kan["contentDetails"]["relatedPlaylists"]["uploads"]
ids = [i["contentDetails"]["videoId"] for i in strony(f"playlistItems?part=contentDetails&maxResults=50&playlistId={upl}")]
info = {}
for k in range(0, len(ids), 50):
    for v in y.req(API + "videos?part=snippet,contentDetails,status,fileDetails&id=" + ",".join(ids[k:k+50]), token=t)["items"]:
        vs = (v.get("fileDetails", {}).get("videoStreams") or [{}])[0]
        w, h = vs.get("widthPixels", 0), vs.get("heightPixels", 0)
        if vs.get("rotation") in ("clockwise", "counterClockwise"): w, h = h, w
        info[v["id"]] = dict(tytul=v["snippet"]["title"], s=y.czas_s(v["contentDetails"]["duration"]), w=w, h=h,
                             stan=v["status"]["privacyStatus"], pub=v["snippet"]["publishedAt"][:10])
shorty = {k for k, v in info.items() if 0 < v["s"] <= 180 and v["h"] >= v["w"] > 0}
niepewne = {k: v for k, v in info.items() if 0 < v["s"] <= 180 and k not in shorty}
pl = {}
for p in strony("playlists?part=snippet,status,contentDetails&mine=true&maxResults=50"):
    el = [(i["id"], i["contentDetails"]["videoId"]) for i in strony(f"playlistItems?part=contentDetails&maxResults=50&playlistId={p['id']}")]
    pl[p["id"]] = dict(tytul=p["snippet"]["title"], stan=p["status"]["privacyStatus"], ile=len(el), el=el)
for pid, p in pl.items():
    print(f"PLAYLISTA {pid} | {p['tytul']} | {p['stan']} | filmów {p['ile']} | w tym Shortów {sum(v in shorty for _, v in p['el'])}")
cel = [pid for pid, p in pl.items() if re.fullmatch(r"\W*shorts?y?\W*", p["tytul"], re.I)]
print("CEL:", cel)
w_celu = {v for pid in cel for _, v in pl[pid]["el"]}
# Starsze filmy nie mają danych o wymiarach: jeśli krótki film jest już w playliście Shorts, to Short.
shorty |= {k for k in niepewne if k in w_celu} | {k for k in ('SL8aky5AmRc', '5GHCBNmiRw0', 'LtBVkLe7NYk') if k in niepewne}
reszta = {k: (v["tytul"], v["s"], v["stan"], [p["tytul"] for p in pl.values() if any(x == k for _, x in p["el"])]) for k, v in niepewne.items() if k not in shorty}
dodac = sorted(shorty - w_celu, key=lambda k: info[k]["pub"])
zdjac = [(i, v, pl[pid]["tytul"]) for pid, p in pl.items() if pid not in cel for i, v in p["el"] if v in shorty]
print("SHORTY:", len(shorty)); [print("  ? NIEPEWNY", k, v) for k, v in reszta.items()]
print("DO DODANIA", len(dodac)); [print("  +", k, info[k]["pub"], info[k]["stan"], info[k]["tytul"]) for k in dodac]
print("DO ZDJĘCIA", len(zdjac)); [print("  -", v, "z:", n, "|", info[v]["tytul"]) for _, v, n in zdjac]
print("DŁUGIE W PLAYLIŚCIE SHORTS:", [(v, info.get(v, {}).get("tytul")) for v in w_celu if v not in shorty])
json.dump(dict(playlisty=pl, dodac=dodac, zdjac=zdjac), open("statystyki/shorty_playlisty.json", "w"), ensure_ascii=False, indent=1)
tagi = json.load(open("shorty_tagi.json")) if os.path.exists("shorty_tagi.json") else {}
for vid, lista in tagi.items():
    v = y.req(API + "videos?part=snippet,status&id=" + vid, token=t)["items"][0]
    sn = v["snippet"]
    if sorted(sn.get("tags", [])) == sorted(lista): print("TAGI bez zmian", vid); continue
    print("TAGI", vid, sn["title"], "->", len(",".join(lista)), "znaków | termin", v["status"].get("publishAt"))
    if DRY: continue
    nowe = {k: sn[k] for k in ("title", "description", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in sn}
    nowe["tags"] = lista
    y.req(API + "videos?part=snippet", json.dumps({"id": vid, "snippet": nowe}).encode(), t, "PUT")
if not DRY and len(cel) == 1:
    ok = 0
    try:
        for k in dodac:
            y.req(API + "playlistItems?part=snippet", json.dumps({"snippet": {"playlistId": cel[0], "resourceId": {"kind": "youtube#video", "videoId": k}}}).encode(), t, "POST"); ok += 1
        for i, v, n in zdjac:
            y.req(API + "playlistItems?id=" + i, None, t, "DELETE"); ok += 1
    except y.Limit as e:
        print("LIMIT – reszta przy następnym uruchomieniu", e)
    print("ZROBIONE operacji:", ok)
