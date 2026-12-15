"""Pobiera transkrypcje (napisy) odcinków z kanału KTO TY JESTEŚ? przez oficjalne YouTube Data API
i zapisuje je jako zwykły tekst w transkrypcje/<ID>.txt (+ transkrypcje/<ID>.json z tytułem i opisem).
Wymaga sekretów: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (zgoda właściciela kanału)."""
import json, os, re, sys, html, urllib.request, urllib.parse, urllib.error

OUT = "transkrypcje"
LIMIT = int(os.environ.get("LIMIT", "15"))   # ile nowych transkrypcji na jedno uruchomienie (limit dzienny API)

def req(url, data=None, token=None, raw=False):
    r = urllib.request.Request(url, data=data)
    if token: r.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(r, timeout=60) as f:
        b = f.read()
    return b if raw else json.loads(b)

def access_token():
    data = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    return req("https://oauth2.googleapis.com/token", data)["access_token"]

def vtt_to_text(vtt):
    lines, last = [], ""
    for l in vtt.splitlines():
        l = l.strip()
        if not l or l.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) or "-->" in l or re.fullmatch(r"\d+", l):
            continue
        l = html.unescape(re.sub(r"<[^>]+>", "", l))
        if l != last:
            lines.append(l); last = l
    return re.sub(r"\s+", " ", " ".join(lines)).strip()

def main():
    tok = access_token()
    os.makedirs(OUT, exist_ok=True)
    ch = req("https://www.googleapis.com/youtube/v3/channels?part=contentDetails&mine=true", token=tok)
    uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    vids, page = [], ""
    while True:
        r = req("https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId="
                + uploads + ("&pageToken=" + page if page else ""), token=tok)
        for it in r["items"]:
            sn = it["snippet"]
            vids.append((sn["resourceId"]["videoId"], sn["title"], sn.get("description", ""), sn.get("publishedAt", "")))
        page = r.get("nextPageToken")
        if not page: break
    pierwsze = [x for x in os.environ.get("PIERWSZE", "").split(",") if x]
    if pierwsze:
        vids.sort(key=lambda v: (v[0] not in pierwsze, pierwsze.index(v[0]) if v[0] in pierwsze else 0))
    done = 0
    try:
        pobierz(tok, vids)
    except urllib.error.HTTPError as e:
        if e.code != 403: raise
        print("Dzienny limit API wyczerpany – reszta jutro.")

def pobierz(tok, vids):
    done = 0
    for vid, title, desc, pub in vids:            # od najnowszych
        if done >= LIMIT: break
        if os.path.exists(f"{OUT}/{vid}.txt") or os.path.exists(f"{OUT}/{vid}.brak"): continue
        caps = req("https://www.googleapis.com/youtube/v3/captions?part=snippet&videoId=" + vid, token=tok)["items"]
        caps = [c for c in caps if c["snippet"]["language"].startswith("pl")] or caps
        caps.sort(key=lambda c: c["snippet"].get("trackKind") == "asr")   # ręczne napisy najpierw
        meta = {"id": vid, "title": title, "description": desc, "published": pub}
        if not caps:
            open(f"{OUT}/{vid}.brak", "w").write("brak napisów\n"); done += 1; continue
        try:
            vtt = req(f"https://www.googleapis.com/youtube/v3/captions/{caps[0]['id']}?tfmt=vtt", token=tok, raw=True).decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 403: raise
            print("Nie udało się pobrać", vid, e); open(f"{OUT}/{vid}.brak", "w").write(str(e) + "\n"); done += 1; continue
        except Exception as e:
            print("Nie udało się pobrać", vid, e); open(f"{OUT}/{vid}.brak", "w").write(str(e) + "\n"); done += 1; continue
        text = vtt_to_text(vtt)
        open(f"{OUT}/{vid}.txt", "w", encoding="utf-8").write(text + "\n")
        json.dump(meta, open(f"{OUT}/{vid}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("OK", vid, title, len(text), "znaków"); done += 1
    print("Gotowe, nowych:", done)

if __name__ == "__main__":
    main()
