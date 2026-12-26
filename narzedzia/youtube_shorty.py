"""Shorty na YouTube: (1) tagi z tagi_shorty.json {id: [tagi]}, (2) wszystkie Shorty tylko w playliście „Shorts”.
DRY=1 – tylko raport. Short = do 3 min i obraz pionowy lub kwadratowy (fileDetails)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from youtube_opisy import req, access_token, API, Limit, czas_s
DRY = os.environ.get("DRY", "1") == "1"
t = access_token()

def strony(url):
    tok, out = "", []
    while True:
        r = req(API + url + (f"&pageToken={tok}" if tok else ""), token=t)
        out += r.get("items", []); tok = r.get("nextPageToken")
        if not tok: return out

up = req(API + "channels?part=contentDetails&mine=true", token=t)["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids = [i["contentDetails"]["videoId"] for i in strony(f"playlistItems?part=contentDetails&maxResults=50&playlistId={up}")]
shorty = {}
for k in range(0, len(ids), 50):
    for v in req(API + "videos?part=snippet,contentDetails,status,fileDetails&id=" + ",".join(ids[k:k+50]), token=t)["items"]:
        if not 0 < czas_s(v["contentDetails"]["duration"]) <= 183: continue
        vs = (v.get("fileDetails", {}).get("videoStreams") or [{}])[0]
        w, h = vs.get("widthPixels", 0), vs.get("heightPixels", 0)
        if vs.get("rotation") in ("clockwise", "counterClockwise"): w, h = h, w
        if w and h and w > h: print("krótki poziomy (pomijam):", v["id"], v["snippet"]["title"][:60]); continue
        if not w: print("brak wymiarów (traktuję jako Short):", v["id"], v["snippet"]["title"][:60])
        shorty[v["id"]] = v
print("Filmów:", len(ids), "Shortów:", len(shorty))
listy = strony("playlists?part=snippet,status,contentDetails&mine=true&maxResults=50")
cel = [p for p in listy if p["snippet"]["title"].strip().lower() in ("shorts", "shorty", "short")]
w_celu, zbedne = set(), []
for p in listy:
    it = strony(f"playlistItems?part=snippet,contentDetails&maxResults=50&playlistId={p['id']}")
    sh = [i for i in it if i["contentDetails"]["videoId"] in shorty]
    print(f"- {p['snippet']['title']} [{p['status']['privacyStatus']}] {p['id']}: filmów {len(it)}, Shortów {len(sh)}")
    if cel and p["id"] == cel[0]["id"]: w_celu = {i["contentDetails"]["videoId"] for i in sh}
    else: zbedne += [(p["snippet"]["title"], i) for i in sh]
print("Playlista Shorts:", cel[0]["id"] if cel else "BRAK", "| brakuje w niej:", len(set(shorty) - w_celu), "| do usunięcia z innych:", len(zbedne))
tagi = json.load(open("tagi_shorty.json", encoding="utf-8")) if os.path.exists("tagi_shorty.json") else {}
try:
    for vid, nowe in tagi.items():
        v = shorty.get(vid)
        if not v: print("nie ma Shorta", vid); continue
        s = v["snippet"]
        if sorted(s.get("tags", [])) == sorted(nowe): continue
        print("Tagi:", vid, s["title"][:50], len(",".join(nowe)), "znaków")
        if DRY and os.environ.get("TYLKO_TAGI") != "1": continue
        body = {"id": vid, "snippet": {k: s[k] for k in ("title", "description", "categoryId", "defaultLanguage", "defaultAudioLanguage") if s.get(k)}}
        body["snippet"]["tags"] = nowe
        req(API + "videos?part=snippet", json.dumps(body).encode(), t, "PUT")
    if not DRY:
        if cel: pid = cel[0]["id"]
        else:
            pid = req(API + "playlists?part=snippet,status", json.dumps({"snippet": {"title": "Shorts", "defaultLanguage": "pl",
                "description": "Krótkie filmy podcastu KTO TY JESTEŚ? o uzależnieniach, trzeźwości, depresji i DDA."},
                "status": {"privacyStatus": "public"}}).encode(), t)["id"]; print("Utworzono playlistę Shorts", pid)
        for vid in ids:
            if vid in shorty and vid not in w_celu and shorty[vid]["status"].get("privacyStatus") != "unlisted":
                req(API + "playlistItems?part=snippet", json.dumps({"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).encode(), t); print("+ Shorts", vid)
        if os.environ.get("USUN") == "1":
            import urllib.request
            for nazwa, i in zbedne:
                r = urllib.request.Request(API + "playlistItems?id=" + i["id"], method="DELETE", headers={"Authorization": "Bearer " + t})
                urllib.request.urlopen(r, timeout=60).read(); print("- z", nazwa, i["contentDetails"]["videoId"])
except Limit as e:
    print("Limit API – dokończę po 9:00.", e)
