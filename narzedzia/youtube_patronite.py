"""Dodaje pod każdym pełnym filmem (>3 min, bez Shortów) jedną linijkę o Patronite, pod linkiem do zapisów.
Usuwa stare, rozrzucone wzmianki o Patronite. DRY=1 – tylko lista."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from youtube_opisy import req, access_token, API, Limit
LINIA = "❤️ Wesprzyj podcast już od 5 zł miesięcznie: https://patronite.pl/ktotyjestes"
STARA = re.compile(r"patronite", re.I)
DRY = os.environ.get("DRY") == "1"
def sek(d):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    return int(m.group(1) or 0)*3600 + int(m.group(2) or 0)*60 + int(m.group(3) or 0) if m else 0
def nowy_opis(d):
    linie = [l for l in d.split("\n") if not STARA.search(l)]
    i = next((k for k, l in enumerate(linie) if "ktotyjestes.eu/jak-pracuje" in l), None)
    if i is None: linie = [LINIA, ""] + linie
    else: linie.insert(i + 1, LINIA)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(linie)).strip()
t = access_token()
up = req(API + "channels?part=contentDetails&mine=true", token=t)["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids, tok = [], ""
while True:
    r = req(API + f"playlistItems?part=contentDetails&maxResults=50&playlistId={up}" + (f"&pageToken={tok}" if tok else ""), token=t)
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]
    tok = r.get("nextPageToken")
    if not tok: break
print("Filmów:", len(ids)); zm = 0
try:
    for k in range(0, len(ids), 50):
        for v in req(API + "videos?part=snippet,contentDetails&id=" + ",".join(ids[k:k+50]), token=t)["items"]:
            if sek(v["contentDetails"]["duration"]) <= 180: continue
            s = v["snippet"]; d = s.get("description", "")
            nd = nowy_opis(d)
            if nd == d.strip() or len(nd) > 4900: continue
            print("Zmiana:", v["id"], s["title"][:60])
            if DRY: continue
            body = {"id": v["id"], "snippet": {"title": s["title"], "description": nd, "categoryId": s["categoryId"],
                    **({"tags": s["tags"]} if s.get("tags") else {}), **({"defaultLanguage": s["defaultLanguage"]} if s.get("defaultLanguage") else {})}}
            req(API + "videos?part=snippet", json.dumps(body).encode(), t, "PUT"); zm += 1
except Limit as e:
    print("Limit API – dokończę po 9:00.", e)
print("Zmieniono:", zm)
