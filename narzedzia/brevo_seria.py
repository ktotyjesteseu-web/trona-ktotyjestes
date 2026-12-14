"""Seria powitalna po pobraniu poradnika: tworzy/aktualizuje 5 szablonów w Brevo (maile/mail1..5.html).
Same szablony niczego nie wysyłają. Wysyłkę uruchamia dopiero automatyzacja w Brevo, włączana po akceptacji Marka.
ID zapisuje w brevo_ustawienia.json (klucz "seria")."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brevo_setup import req, PLIK
sys.path.insert(0, "maile")
from tresci import MAILE

ust = json.load(open(PLIK, encoding="utf-8"))
seria = ust.get("seria", {})
for i, m in enumerate(MAILE, 1):
    html = open(f"maile/mail{i}.html", encoding="utf-8").read()
    t = {"templateName": f"Seria powitalna {i}/5 – {m['temat']}", "subject": m["temat"],
         "sender": {"name": "Marek Środziński – KTO TY JESTEŚ?", "email": ust["nadawca"]},
         "replyTo": "kontakt@ktotyjestes.eu", "htmlContent": html, "isActive": True}
    k = str(i)
    if seria.get(k):
        req("PUT", f"/smtp/templates/{seria[k]}", t)
    else:
        seria[k] = req("POST", "/smtp/templates", t)["id"]
    print(i, seria[k], m["temat"])
ust["seria"] = seria
json.dump(ust, open(PLIK, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
