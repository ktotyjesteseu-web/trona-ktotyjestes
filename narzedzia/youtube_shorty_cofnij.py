"""Cofa zmiany automatu opisów w Shortach (do 3 minut): usuwa dodaną pierwszą linię
i stopkę z opisu oraz usuwa nasz komentarz. Stan w yt_linki.json (pole "short_cofniety").
DRY=1 = tylko podgląd."""
import json, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from youtube_opisy import req, access_token, API, GORA, DOL, czas_s, Limit, STAN

DRY = os.environ.get("DRY") == "1"


def czysty_opis(opis):
    o = opis.strip()
    if o.startswith(GORA):
        o = o[len(GORA):].lstrip("\n")
    if o.endswith(DOL):
        o = o[:-len(DOL)].rstrip("\n")
    return o


def main():
    stan = json.load(open(STAN, encoding="utf-8")) if os.path.exists(STAN) else {}
    kandydaci = [k for k, v in stan.items() if (v.get("opis") or v.get("komentarz")) and not v.get("short_cofniety")]
    tok = access_token()
    dzis = datetime.date.today().isoformat()
    cofniete = 0
    try:
        for i in range(0, len(kandydaci), 50):
            r = req(API + "videos?part=snippet,contentDetails&id=" + ",".join(kandydaci[i:i+50]), token=tok)
            for v in r.get("items", []):
                if czas_s(v["contentDetails"].get("duration", "")) > 180:
                    continue
                vid, sn = v["id"], v["snippet"]
                s = stan[vid]
                print(f"- Short {vid}: {sn['title'][:60]}")
                nowy = czysty_opis(sn.get("description", ""))
                if nowy != sn.get("description", "").strip():
                    if DRY:
                        print("  [podgląd] przywróciłbym opis:", nowy[:100].replace("\n", " / "))
                    else:
                        body = {"id": vid, "snippet": {"title": sn["title"], "description": nowy,
                                "categoryId": sn["categoryId"]}}
                        for k in ("tags", "defaultLanguage", "defaultAudioLanguage"):
                            if sn.get(k): body["snippet"][k] = sn[k]
                        req(API + "videos?part=snippet", json.dumps(body).encode(), tok, "PUT")
                        print("  opis przywrócony")
                kid = s.get("komentarz", "")
                if kid.startswith("Ug"):
                    if DRY:
                        print("  [podgląd] usunąłbym komentarz", kid)
                    else:
                        try:
                            req(API + "comments?id=" + kid, None, tok, "DELETE")
                            print("  komentarz usunięty")
                        except RuntimeError as e:
                            if "404" in str(e) or "commentNotFound" in str(e):
                                print("  komentarza już nie ma")
                            else:
                                raise
                if not DRY:
                    s["short_cofniety"] = dzis
                    s.pop("opis", None); s.pop("komentarz", None)
                    s["short"] = True
                cofniete += 1
    except Limit as e:
        print("Limit API – dokończę przy następnym uruchomieniu:", e)
    finally:
        if not DRY:
            json.dump(stan, open(STAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Cofnięto w Shortach: {cofniete}")


if __name__ == "__main__":
    main()
