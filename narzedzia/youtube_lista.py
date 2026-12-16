"""Lista pełnych odcinków kanału (bez Shortów: > 4 min) do podcastu + kwadratowe okładki odcinków z miniatur YouTube.
Zapisuje podcast_odcinki.json i www/podcast/img/<id>.jpg."""
import json, os, re, sys, urllib.request, io
sys.path.insert(0, os.path.dirname(__file__))
from youtube_opisy import req, access_token, API, czas_s
from PIL import Image, ImageFilter, ImageEnhance
t = access_token()
up = req(API + "channels?part=contentDetails&mine=true", token=t)["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids, tok = [], ""
while True:
    r = req(API + f"playlistItems?part=contentDetails&maxResults=50&playlistId={up}" + (f"&pageToken={tok}" if tok else ""), token=t)
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
    if not tok: break
out = []
for k in range(0, len(ids), 50):
    for v in req(API + "videos?part=snippet,contentDetails,status&id=" + ",".join(ids[k:k+50]), token=t)["items"]:
        d = czas_s(v["contentDetails"]["duration"])
        if d <= 240 or v["status"]["privacyStatus"] != "public": continue
        s = v["snippet"]
        out.append({"id": v["id"], "tytul": s["title"], "data": s["publishedAt"], "sekundy": d, "opis": s.get("description", ""),
                    "miniatura": (s["thumbnails"].get("maxres") or s["thumbnails"].get("standard") or s["thumbnails"]["high"])["url"]})
out.sort(key=lambda x: x["data"])
json.dump(out, open("podcast_odcinki.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Pełnych odcinków:", len(out), "łącznie godzin:", round(sum(x["sekundy"] for x in out) / 3600, 1))
os.makedirs("www/podcast/img", exist_ok=True)
for x in out:
    try:
        im = Image.open(io.BytesIO(urllib.request.urlopen(x["miniatura"], timeout=30).read())).convert("RGB")
    except Exception as e:
        print("brak miniatury", x["id"], e); continue
    S = 1500
    bg = im.resize((S * im.width // im.height, S)).crop(((S * im.width // im.height - S) // 2, 0, (S * im.width // im.height + S) // 2, S))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.45)
    fg = im.resize((S, S * im.height // im.width), Image.LANCZOS)
    bg.paste(fg, (0, (S - fg.height) // 2))
    bg.save(f"www/podcast/img/{x['id']}.jpg", quality=88)
print("okładki gotowe")
