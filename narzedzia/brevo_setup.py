"""Jednorazowa konfiguracja Brevo dla zapisów na poradnik: folder i lista kontaktów + szablon maila
z potwierdzeniem zapisu (double opt-in). Wynik (ID) zapisuje w brevo_ustawienia.json.
Wymaga sekretu BREVO_API_KEY. Bezpieczne do ponownego uruchomienia (nie tworzy duplikatów)."""
import json, os, sys, urllib.request, urllib.error

API = "https://api.brevo.com/v3"
PLIK = "brevo_ustawienia.json"
LISTA = "Poradnik – Pierwsze 30 dni"
SZABLON = "Potwierdzenie zapisu – poradnik 30 dni"

def req(method, path, data=None):
    r = urllib.request.Request(API + path, method=method, data=json.dumps(data).encode() if data is not None else None,
                               headers={"api-key": os.environ["BREVO_API_KEY"], "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=30) as f:
            b = f.read()
            return json.loads(b) if b else {}
    except urllib.error.HTTPError as e:
        sys.exit(f"Brevo {method} {path}: HTTP {e.code} {e.read().decode('utf-8','replace')[:400]}")

HTML = """<!doctype html><html lang="pl"><body style="margin:0;background:#f4f1ea;font-family:Arial,Helvetica,sans-serif;color:#111">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f4f1ea;padding:24px 0"><tr><td align="center">
<table role="presentation" width="560" cellpadding="0" cellspacing="0" style="max-width:560px;background:#ffffff;border-radius:12px;overflow:hidden">
<tr><td style="background:#0b0b0b;padding:22px 28px;color:#ffc629;font-weight:bold;letter-spacing:2px;font-size:13px">KTO TY JESTEŚ? · PORADNIK</td></tr>
<tr><td style="padding:28px;font-size:17px;line-height:1.55">
<p style="margin:0 0 14px">Cześć,</p>
<p style="margin:0 0 14px">dziękuję za zapis na poradnik <b>„Pierwsze 30 dni bez alkoholu”</b> z dzienniczkiem głodu alkoholowego.</p>
<p style="margin:0 0 22px">Kliknij przycisk poniżej, żeby potwierdzić, że to Twój adres. Zaraz potem pobierzesz poradnik.</p>
<p style="margin:0 0 26px"><a href="{{ doubleoptin }}" style="background:#ffc629;color:#0b0b0b;text-decoration:none;font-weight:bold;padding:14px 26px;border-radius:10px;display:inline-block;font-size:17px">Potwierdzam i pobieram poradnik</a></p>
<p style="margin:0 0 14px">Jeśli to nie Ty zapisałeś się na poradnik, po prostu zignoruj tę wiadomość. Bez kliknięcia nie zapiszę Twojego adresu.</p>
<p style="margin:0 0 4px">Pozdrawiam,<br><b>Marek Środziński</b><br>podcast KTO TY JESTEŚ? · <a href="https://ktotyjestes.eu" style="color:#111">ktotyjestes.eu</a></p>
</td></tr>
<tr><td style="padding:16px 28px 24px;font-size:12px;line-height:1.5;color:#555;border-top:1px solid #eee">
Administratorem danych jest Marek Środziński, kontakt@ktotyjestes.eu. Adres e-mail przetwarzam na podstawie Twojej zgody, żeby wysłać poradnik i (jeśli zechcesz) rzadkie wiadomości o nowych materiałach. Zgodę możesz wycofać w każdej chwili. Więcej: <a href="https://ktotyjestes.eu/polityka-prywatnosci/" style="color:#555">polityka prywatności</a>.
W sytuacji zagrożenia życia dzwoń pod 112. Telefon zaufania dla dorosłych: 116 123.
</td></tr></table></td></tr></table></body></html>"""


HTML_P = HTML.replace("KTO TY JESTEŚ? · PORADNIK", "KTO TY JESTEŚ? · PRZEDSPRZEDAŻ").replace(
 'dziękuję za zapis na poradnik <b>„Pierwsze 30 dni bez alkoholu”</b> z dzienniczkiem głodu alkoholowego.',
 'dziękuję za zamówienie w przedsprzedaży przewodnika <b>„Pije i nie chce się leczyć. Co może zrobić rodzina”</b>.').replace(
 'Kliknij przycisk poniżej, żeby potwierdzić, że to Twój adres. Zaraz potem pobierzesz poradnik.',
 'Kliknij przycisk poniżej, żeby potwierdzić, że to Twój adres. W dniu premiery, 29 grudnia 2026, wyślę Ci link do zakupu. Teraz nic nie płacisz.').replace(
 'Potwierdzam i pobieram poradnik', 'Potwierdzam zapis').replace(
 'Jeśli to nie Ty zapisałeś się na poradnik,', 'Jeśli to nie Ty zapisałeś się,').replace(
 'żeby wysłać poradnik i (jeśli zechcesz)', 'żeby wysłać informację o premierze przewodnika i (jeśli zechcesz)')

def przedsprzedaz(ust, nad):
    if not ust.get("przed_list_id"):
        listy = req("GET", "/contacts/lists?limit=50").get("lists", [])
        nazwa = "Przedsprzedaż – Pije i nie chce się leczyć"
        l = next((x for x in listy if x["name"] == nazwa), None)
        if not l:
            foldery = req("GET", "/contacts/folders?limit=50").get("folders", [])
            f = next((x for x in foldery if x["name"] == "Strona ktotyjestes.eu"), None) or req("POST", "/contacts/folders", {"name": "Strona ktotyjestes.eu"})
            l = req("POST", "/contacts/lists", {"name": nazwa, "folderId": f["id"]})
        ust["przed_list_id"] = l["id"]
    t = {"templateName": "Potwierdzenie – przedsprzedaż przewodnika", "subject": "Potwierdź zamówienie w przedsprzedaży – premiera 29 grudnia",
         "sender": {"name": "Marek Środziński – KTO TY JESTEŚ?", "email": nad["email"]},
         "replyTo": "kontakt@ktotyjestes.eu", "htmlContent": HTML_P, "tag": "optin", "isActive": True}
    if ust.get("przed_template_id"):
        req("PUT", f"/smtp/templates/{ust['przed_template_id']}", t)
    else:
        ust["przed_template_id"] = req("POST", "/smtp/templates", t)["id"]

def main():
    ust = json.load(open(PLIK, encoding="utf-8")) if os.path.exists(PLIK) else {}
    # nadawca
    sendery = req("GET", "/senders").get("senders", [])
    print("Nadawcy w Brevo:", [(s["email"], s.get("active")) for s in sendery])
    nad = next((s for s in sendery if s["email"].lower() == "noreply@ktotyjestes.eu" and s.get("active")), None) \
          or next((s for s in sendery if s.get("active")), None)
    if not nad:
        sys.exit("Brak aktywnego nadawcy w Brevo – trzeba zweryfikować kontakt@ktotyjestes.eu (Senders, domains).")
    # lista
    if not ust.get("list_id"):
        listy = req("GET", "/contacts/lists?limit=50").get("lists", [])
        l = next((x for x in listy if x["name"] == LISTA), None)
        if not l:
            foldery = req("GET", "/contacts/folders?limit=50").get("folders", [])
            f = next((x for x in foldery if x["name"] == "Strona ktotyjestes.eu"), None) or req("POST", "/contacts/folders", {"name": "Strona ktotyjestes.eu"})
            l = req("POST", "/contacts/lists", {"name": LISTA, "folderId": f["id"]})
        ust["list_id"] = l["id"]
    # szablon double opt-in (tag "optin" jest wymagany przez Brevo)
    t = {"templateName": SZABLON, "subject": "Potwierdź zapis i pobierz poradnik „Pierwsze 30 dni bez alkoholu”",
         "sender": {"name": "Marek Środziński – KTO TY JESTEŚ?", "email": nad["email"]},
         "replyTo": "kontakt@ktotyjestes.eu", "htmlContent": HTML, "tag": "optin", "isActive": True}
    if ust.get("doi_template_id"):
        req("PUT", f"/smtp/templates/{ust['doi_template_id']}", t)
    else:
        ust["doi_template_id"] = req("POST", "/smtp/templates", t)["id"]
    przedsprzedaz(ust, nad)
    ust["nadawca"] = nad["email"]
    json.dump(ust, open(PLIK, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Gotowe:", ust)

if __name__ == "__main__":
    main()
