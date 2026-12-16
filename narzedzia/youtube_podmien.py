"""Podmienia w opisach WSZYSTKICH filmów kanału stare linki do podcastu na nowy link Spotify.
DRY=1 – tylko lista. Kończy się czysto przy wyczerpaniu limitu (uruchom ponownie po 9:00)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from youtube_opisy import req, access_token, API, Limit
NOWY = "https://open.spotify.com/show/6BpLZTTZBNxmoYYwVRCvNo"
STARE = re.compile(r"https?://(?:spoti\.fi/[A-Za-z0-9]+|anchor\.fm/\S+|podcasters\.spotify\.com/\S+|creators\.spotify\.com/\S+|open\.spotify\.com/show/(?!6BpLZTTZBNxmoYYwVRCvNo)\S+)")
DRY = os.environ.get("DRY") == "1"
t = access_token()
ch = req(API + "channels?part=contentDetails&mine=true", token=t)["items"][0]
up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
ids, tok = [], ""
while True:
    r = req(API + f"playlistItems?part=contentDetails&maxResults=50&playlistId={up}" + (f"&pageToken={tok}" if tok else ""), token=t)
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]
    tok = r.get("nextPageToken")
    if not tok: break
print("Filmów:", len(ids))
zm = 0
try:
    for k in range(0, len(ids), 50):
        vs = req(API + "videos?part=snippet&id=" + ",".join(ids[k:k+50]), token=t)["items"]
        for v in vs:
            s = v["snippet"]; d = s.get("description", "")
            if not STARE.search(d): continue
            nd = STARE.sub(NOWY, d)
            print("Podmiana:", v["id"], s["title"][:60], "|", ", ".join(sorted(set(STARE.findall(d))))[:120])
            if DRY: continue
            body = {"id": v["id"], "snippet": {"title": s["title"], "description": nd, "categoryId": s["categoryId"],
                    **({"tags": s["tags"]} if s.get("tags") else {}), **({"defaultLanguage": s["defaultLanguage"]} if s.get("defaultLanguage") else {})}}
            req(API + "videos?part=snippet", json.dumps(body).encode(), t, "PUT"); zm += 1
except Limit as e:
    print("Limit API – dokończę po 9:00.", e)
print("Zmieniono:", zm)
