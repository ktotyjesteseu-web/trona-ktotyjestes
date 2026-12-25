"""Dodaje w opisach filmów o alkoholu, DDA i współuzależnieniu linię o przewodniku dla rodziny,
NAD linią z bezpłatną rozmową. Bez komentarzy (przypięty komentarz zostaje z zaproszeniem na rozmowę).
Shortów nie rusza. Szanuje trwające testy A/B (pomin_do w yt_linki.json). DRY=1 = podgląd."""
import json, os, re, datetime, sys
sys.path.insert(0, os.path.dirname(__file__))
from youtube_opisy import req, access_token, czas_s, Limit, API, GORA, STAN

URL = "https://ktotyjestes.eu/pije-i-nie-chce-sie-leczyc/"
LINIA = f"📘 Dla rodziny osoby pijącej – przewodnik „Pije i nie chce się leczyć. Co może zrobić rodzina”: {URL}"
DRY = os.environ.get("DRY") == "1"
TEMATY = re.compile(r"alkohol|pij[eąę]|picie|picia|pić|pijan|trzeźw|abstynen|odwyk|kac\b|DDA|dorosł\w* dzieci|współuzależ|wspoluzalez|rodzin|bliski|żona|mąż|ojciec|ojca", re.I)
WYKLUCZ = re.compile(r"benzodiazep|xanax|relanium|clonazepam|lorafen|depresj(?!.*alkohol)", re.I)

def main():
    stan = json.load(open(STAN, encoding="utf-8")) if os.path.exists(STAN) else {}
    tok = access_token()
    up = req(API + "channels?part=contentDetails&mine=true", token=tok)["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, page = [], ""
    while True:
        r = req(API + "playlistItems?part=contentDetails&maxResults=50&playlistId=" + up + ("&pageToken=" + page if page else ""), token=tok)
        ids += [it["contentDetails"]["videoId"] for it in r["items"]]; page = r.get("nextPageToken")
        if not page: break
    filmy = []
    for i in range(0, len(ids), 50):
        filmy += req(API + "videos?part=snippet,statistics,status,contentDetails&id=" + ",".join(ids[i:i+50]), token=tok)["items"]
    filmy.sort(key=lambda v: int(v.get("statistics", {}).get("viewCount", 0)), reverse=True)
    dzis = datetime.date.today().isoformat(); n = 0
    try:
        for v in filmy:
            vid, sn = v["id"], v["snippet"]
            if v.get("status", {}).get("privacyStatus") != "public": continue
            if czas_s(v.get("contentDetails", {}).get("duration", "")) <= 180: continue
            s = stan.get(vid, {})
            if s.get("pomin_do") and dzis < s["pomin_do"]:
                print(f"- pomijam (test A/B): {sn['title'][:60]}"); continue
            tekst = sn["title"] + " " + " ".join(sn.get("tags", []))
            if not TEMATY.search(tekst) or (WYKLUCZ.search(sn["title"]) and not re.search(r"alkohol", sn["title"], re.I)):
                continue
            opis = sn.get("description", "")
            if URL in opis: continue
            if GORA in opis:
                nowy = opis.replace(GORA, LINIA + "\n" + GORA, 1)
            else:
                nowy = LINIA + "\n\n" + opis
            if len(nowy) > 4990:
                print(f"- za długi opis, pomijam: {sn['title'][:60]}"); continue
            print(f"- {vid} ({v['statistics'].get('viewCount','0')} wyśw.) {sn['title'][:70]}")
            if DRY: continue
            body = {"id": vid, "snippet": {"title": sn["title"], "description": nowy, "categoryId": sn["categoryId"]}}
            for k in ("tags", "defaultLanguage", "defaultAudioLanguage"):
                if sn.get(k): body["snippet"][k] = sn[k]
            req(API + "videos?part=snippet", json.dumps(body).encode(), tok, "PUT")
            stan.setdefault(vid, {})["przewodnik"] = dzis; n += 1
    except Limit as e:
        print("Limit API – reszta przy kolejnym uruchomieniu.", e)
    finally:
        if not DRY: json.dump(stan, open(STAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Zaktualizowano opisów:", n)

if __name__ == "__main__":
    main()
