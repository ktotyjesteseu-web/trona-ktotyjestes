"""Podsumowanie licznika odwiedzin (pliki cache/statystyki-RRRR-MM.json pobrane z serwera do katalogu pobrane/).
Zapisuje statystyki/RRRR-MM.json (zbiorcze liczby) i statystyki/podsumowanie.md."""
import json, glob, os, datetime, collections
os.makedirs("statystyki", exist_ok=True)
wszystko = {}
for f in sorted(glob.glob("pobrane/statystyki-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    json.dump(d, open("statystyki/" + os.path.basename(f).replace("statystyki-", ""), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    wszystko.update(d)
dzis = datetime.date.today()
def okres(dni):
    od = (dzis - datetime.timedelta(days=dni)).isoformat()
    w, o = collections.Counter(), collections.Counter()
    for dzien, v in wszystko.items():
        if dzien >= od:
            w.update(v.get("wejscia", {})); o.update(v.get("odslony", {}))
    return w, o
lin = [f"# Statystyki strony ktotyjestes.eu", f"Stan na {dzis.isoformat()}. Bez wejść Marka i automatów.", ""]
for dni, nazwa in ((7, "Ostatnie 7 dni"), (30, "Ostatnie 30 dni")):
    w, o = okres(dni)
    lin += [f"## {nazwa}", f"Wejścia (wizyty): {sum(w.values())} · odsłony stron: {sum(o.values())}", "", "Skąd przyszli:"]
    lin += [f"- {k}: {v}" for k, v in w.most_common()] or ["- brak danych"]
    lin += ["", "Najczęściej otwierane strony:"] + ([f"- {k}: {v}" for k, v in o.most_common(10)] or ["- brak danych"]) + [""]
open("statystyki/podsumowanie.md", "w", encoding="utf-8").write("\n".join(lin))
print("\n".join(lin))
