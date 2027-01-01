"""Komentarze pod wybranymi filmami.
TRYB=pobierz – zapisuje do komentarze/bez_odpowiedzi.json wątki, pod którymi kanał jeszcze nie odpowiedział.
TRYB=odpowiedz – publikuje odpowiedzi z komentarze/odpowiedzi.json ({"id_watku": "tekst"}) jako kanał,
  pomija już wysłane (komentarze/wyslane.json). Odpowiedzi zatwierdza Marek."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from youtube_opisy import req, access_token, API, Limit

KANAL = "UCNusieepc7t_GyHy7hBfenw"
FILMY = [f for f in os.environ.get("FILMY", "").split(",") if f.strip()]
if not FILMY:  # domyślnie wszystkie pełne odcinki (podcast_odcinki.json)
    FILMY = [o["id"] for o in json.load(open("podcast_odcinki.json", encoding="utf-8"))]
TRYB = os.environ.get("TRYB", "pobierz")
os.makedirs("komentarze", exist_ok=True)

def pobierz(tok):
    wynik = []
    for v in FILMY:
        page = ""
        while True:
            d = req(f"{API}commentThreads?part=snippet,replies&videoId={v}&maxResults=100&textFormat=plainText" + (f"&pageToken={page}" if page else ""), token=tok)
            for t in d.get("items", []):
                top = t["snippet"]["topLevelComment"]["snippet"]
                if top.get("authorChannelId", {}).get("value") == KANAL:
                    continue
                odp = t.get("replies", {}).get("comments", [])
                if t["snippet"].get("totalReplyCount", 0) > len(odp):
                    odp = req(f"{API}comments?part=snippet&parentId={t['id']}&maxResults=100&textFormat=plainText", token=tok).get("items", [])
                if any(c["snippet"].get("authorChannelId", {}).get("value") == KANAL for c in odp):
                    continue
                wynik.append({"id": t["id"], "film": v, "autor": top.get("authorDisplayName"),
                              "data": top.get("publishedAt", "")[:10], "polubienia": top.get("likeCount", 0),
                              "odp_innych": len(odp), "tekst": top.get("textDisplay", "")})
            page = d.get("nextPageToken")
            if not page:
                break
        print(v, "bez odpowiedzi:", sum(1 for w in wynik if w["film"] == v))
    json.dump(wynik, open("komentarze/bez_odpowiedzi.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def odpowiedz(tok):
    odp = json.load(open("komentarze/odpowiedzi.json", encoding="utf-8"))
    p = "komentarze/wyslane.json"
    wysl = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    try:
        for tid, tekst in odp.items():
            if tid in wysl or not tekst.strip():
                continue
            r = req(f"{API}comments?part=snippet", json.dumps({"snippet": {"parentId": tid, "textOriginal": tekst}}).encode(), tok, "POST")
            wysl[tid] = r.get("id", "ok")
            print("wysłano", tid)
    except Limit as e:
        print("Limit API – dokończę następnym razem:", e)
    finally:
        json.dump(wysl, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def wszystkie(tok):
    """wszystkie watki (bez autorow) do logu – do analizy pytan widzow"""
    for v in FILMY:
        print("### FILM", v); page = ""
        while True:
            d = req(f"{API}commentThreads?part=snippet&videoId={v}&maxResults=100&textFormat=plainText" + (f"&pageToken={page}" if page else ""), token=tok)
            for t in d.get("items", []):
                c = t["snippet"]["topLevelComment"]["snippet"]
                print("KOM", c.get("publishedAt", "")[:10], "lajki", c.get("likeCount", 0), "odp", t["snippet"].get("totalReplyCount", 0), "MAREK" if c.get("authorChannelId", {}).get("value") == KANAL else "", "|", c.get("textDisplay", "").replace("\n", " "))
            page = d.get("nextPageToken")
            if not page: break

tok = access_token()
if TRYB == "wszystkie": wszystkie(tok); sys.exit()
pobierz(tok) if TRYB == "pobierz" else odpowiedz(tok)
