"""Dodaje do opisów filmów kanału KTO TY JESTEŚ? zaproszenie na bezpłatną rozmowę (pierwsza linia)
i stopkę (112 / 116 123 + strona), a pod każdym filmem komentarz z zaproszeniem.
Kolejność: od najczęściej oglądanych. Nowe filmy dostają to samo przy kolejnym uruchomieniu.
Stan zapisywany w yt_linki.json. Przy wyczerpaniu dziennego limitu API kończy i kontynuuje następnego dnia.
Wymaga sekretów: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.  DRY=1 = tylko podgląd, bez zmian."""
import json, os, sys, urllib.request, urllib.parse, urllib.error, datetime

STAN = "yt_linki.json"
MAX = int(os.environ.get("MAX", "55"))          # ile filmów na jedno uruchomienie (ok. 100 jednostek limitu na film)
DRY = os.environ.get("DRY") == "1"
ZNACZNIK = "ktotyjestes.eu/jak-pracuje/#zapisy"
GORA = "👉 Bezpłatna, 15-minutowa rozmowa ze mną: https://ktotyjestes.eu/jak-pracuje/#zapisy"
DOL = ("Jeśli jesteś w kryzysie, zadzwoń pod 112 albo na telefon zaufania 116 123.\n"
       "Więcej: https://ktotyjestes.eu")
KOMENTARZ = ("Jeśli rozpoznajesz się w tym odcinku i chcesz porozmawiać, zapisz się na bezpłatną, "
             "15-minutową rozmowę: https://ktotyjestes.eu/jak-pracuje/#zapisy\nBez oceniania. Marek")
API = "https://www.googleapis.com/youtube/v3/"

class Limit(Exception): pass

def req(url, data=None, token=None, method=None):
    r = urllib.request.Request(url, data=data, method=method)
    if token: r.add_header("Authorization", "Bearer " + token)
    if data is not None and token: r.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(r, timeout=60) as f:
            return json.loads(f.read() or b"{}")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        if "quotaExceeded" in body or "dailyLimitExceeded" in body or "rateLimitExceeded" in body:
            raise Limit(body[:200])
        raise RuntimeError(f"HTTP {e.code}: {body[:400]}")

def access_token():
    data = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    return req("https://oauth2.googleapis.com/token", data)["access_token"]

def nowy_opis(opis):
    opis = opis.strip()
    if ZNACZNIK in opis:
        return None
    if len(opis) + len(GORA) + len(DOL) + 4 <= 4900:
        return GORA + "\n\n" + opis + "\n\n" + DOL
    if len(opis) + len(GORA) + 2 <= 4900:
        return GORA + "\n\n" + opis
    return False   # za długi opis – pomijamy

def czas_s(iso):
    import re
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 10**6
    h, mi, se = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + se


def main():
    stan = json.load(open(STAN, encoding="utf-8")) if os.path.exists(STAN) else {}
    tok = access_token()
    ch = req(API + "channels?part=contentDetails&mine=true", token=tok)
    uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, page = [], ""
    while True:
        r = req(API + "playlistItems?part=contentDetails&maxResults=50&playlistId=" + uploads
                + ("&pageToken=" + page if page else ""), token=tok)
        ids += [it["contentDetails"]["videoId"] for it in r["items"]]
        page = r.get("nextPageToken")
        if not page: break
    filmy = []
    for i in range(0, len(ids), 50):
        r = req(API + "videos?part=snippet,statistics,status,contentDetails&id=" + ",".join(ids[i:i+50]), token=tok)
        filmy += r["items"]
    filmy.sort(key=lambda v: int(v.get("statistics", {}).get("viewCount", 0)), reverse=True)
    print(f"Filmów na kanale: {len(filmy)}")
    zrobione = 0
    dzis = datetime.date.today().isoformat()
    try:
        for v in filmy:
            vid, sn = v["id"], v["snippet"]
            s = stan.setdefault(vid, {})
            if s.get("opis") and s.get("komentarz"):
                continue
            # Trwa test A/B tytułu - zapis snippetu przez API mógłby go przerwać.
            if s.get("pomin_do") and dzis < s["pomin_do"]:
                continue
            if v.get("status", {}).get("privacyStatus") != "public":
                continue
            # Shortów nie ruszamy (decyzja Marka) - do ok. 3 minut.
            if czas_s(v.get("contentDetails", {}).get("duration", "")) <= 180:
                continue
            if zrobione >= MAX:
                break
            wyswietlenia = v.get("statistics", {}).get("viewCount", "0")
            print(f"- {vid} ({wyswietlenia} wyśw.) {sn['title'][:60]}")
            if not s.get("opis"):
                nowy = nowy_opis(sn.get("description", ""))
                if nowy is None:
                    s["opis"] = "było wcześniej"
                elif nowy is False:
                    s["opis"] = "pominięty – za długi opis"; print("  opis za długi, pomijam")
                elif DRY:
                    print("  [podgląd] nowy opis zaczyna się od:", nowy[:120].replace("\n", " / "))
                else:
                    body = {"id": vid, "snippet": {"title": sn["title"], "description": nowy,
                            "categoryId": sn["categoryId"]}}
                    for k in ("tags", "defaultLanguage", "defaultAudioLanguage"):
                        if sn.get(k): body["snippet"][k] = sn[k]
                    req(API + "videos?part=snippet", json.dumps(body).encode(), tok, "PUT")
                    s["opis"] = dzis; print("  opis zaktualizowany")
            if not s.get("komentarz"):
                if DRY:
                    print("  [podgląd] dodałbym komentarz")
                else:
                    body = {"snippet": {"videoId": vid, "topLevelComment": {"snippet": {"textOriginal": KOMENTARZ}}}}
                    try:
                        r = req(API + "commentThreads?part=snippet", json.dumps(body).encode(), tok, "POST")
                        s["komentarz"] = r.get("id", dzis); print("  komentarz dodany")
                    except RuntimeError as e:
                        if "commentsDisabled" in str(e) or "forbidden" in str(e).lower():
                            s["komentarz"] = "komentarze wyłączone"; print("  komentarze wyłączone")
                        else:
                            raise
            zrobione += 1
    except Limit as e:
        print("Dzienny limit API wyczerpany – kontynuacja przy następnym uruchomieniu.", e)
    finally:
        if not DRY:
            stan = {k: v for k, v in stan.items() if v}
            json.dump(stan, open(STAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pozostalo = sum(1 for v in filmy if v.get("status", {}).get("privacyStatus") == "public"
                    and czas_s(v.get("contentDetails", {}).get("duration", "")) > 180
                    and not (stan.get(v["id"], {}).get("opis") and stan.get(v["id"], {}).get("komentarz")))
    print(f"Przetworzono w tym uruchomieniu: {zrobione}. Zostało: {pozostalo}.")

if __name__ == "__main__":
    try:
        main()
    except Limit:
        print("Dzienny limit API wyczerpany – spróbuję przy następnym uruchomieniu.")
