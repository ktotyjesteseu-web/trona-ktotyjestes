"""Podsumowanie licznika odwiedzin (pliki cache/statystyki-RRRR-MM.json pobrane z serwera do katalogu pobrane/).
Zapisuje statystyki/RRRR-MM.json (zbiorcze liczby) i statystyki/podsumowanie.md."""
import json, glob, os, datetime, collections
os.makedirs("statystyki", exist_ok=True)
wszystko = {}
for f in sorted(glob.glob("pobrane/statystyki-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    json.dump(d, open("statystyki/" + os.path.basename(f).replace("statystyki-", ""), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    wszystko.update(d)
# Strony techniczne (wyłączanie urządzeń Marka, testy) nie są wizytami: odejmij je od wyniku.
TECH, BEZ = ("/nie-licz-mnie", "/test-sprawdzenie"), "Bezpośrednio (wpisany adres, zakładka lub aplikacja)"
for v in wszystko.values():
    o, w = v.get("odslony", {}), v.get("wejscia", {})
    ile = sum(o.pop(k) for k in [k for k in o if k.startswith(TECH)])
    if ile and BEZ in w:
        w[BEZ] -= ile
        if w[BEZ] <= 0: del w[BEZ]
# Wejścia sprawdzające Claude'a, które licznik policzył, zanim jego przeglądarka została wyłączona: (dzień, strona, ile).
WLASNE = [("2026-12-26", "/pije-i-nie-chce-sie-leczyc/", 1)]
for dzien, strona, ile in WLASNE:
    v = wszystko.get(dzien, {}); o, w = v.get("odslony", {}), v.get("wejscia", {})
    for d, k in ((o, strona), (w, BEZ)):
        if k in d:
            d[k] -= ile
            if d[k] <= 0: del d[k]
dzis = datetime.date.today()
def okres(dni):
    od = (dzis - datetime.timedelta(days=dni)).isoformat()
    w, o = collections.Counter(), collections.Counter()
    for dzien, v in wszystko.items():
        if dzien >= od:
            w.update(v.get("wejscia", {})); o.update(v.get("odslony", {}))
    return w, o
lin = [f"# Statystyki strony ktotyjestes.eu", f"Stan na {dzis.isoformat()}. Bez wejść Marka, Claude'a i automatów.", ""]
for dni, nazwa in ((7, "Ostatnie 7 dni"), (30, "Ostatnie 30 dni")):
    w, o = okres(dni)
    lin += [f"## {nazwa}", f"Wejścia (wizyty): {sum(w.values())} · odsłony stron: {sum(o.values())}", "", "Skąd przyszli:"]
    lin += [f"- {k}: {v}" for k, v in w.most_common()] or ["- brak danych"]
    lin += ["", "Najczęściej otwierane strony:"] + ([f"- {k}: {v}" for k, v in o.most_common(10)] or ["- brak danych"]) + [""]
open("statystyki/podsumowanie.md", "w", encoding="utf-8").write("\n".join(lin))
print("\n".join(lin))
