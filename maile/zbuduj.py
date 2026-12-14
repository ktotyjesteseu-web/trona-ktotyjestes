import base64, sys
sys.path.insert(0, '/home/claude/maile')
from tresci import MAILE

GRAF = "https://ktotyjestes.eu/grafiki/maile/"

def mail_html(m, podglad=False):
    if podglad:
        img = "data:image/jpeg;base64," + base64.b64encode(open(f"/home/claude/maile/g/{m['grafika']}", "rb").read()).decode()
        powitanie = "Cześć Tomek,"
        wypisz = "#"
    else:
        img = GRAF + m["grafika"]
        powitanie = "Cześć{% if contact.FIRSTNAME %} {{ contact.FIRSTNAME }}{% endif %},"
        wypisz = "{{ unsubscribe }}"
    p = "".join(f'<p style="margin:0 0 16px">{a}</p>' for a in m["akapity"])
    extra = ""
    if m["film"]:
        vid, tytul = m["film"]
        thumb = f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
        extra += (f'<a href="https://www.youtube.com/watch?v={vid}" style="display:block;text-decoration:none;color:#111;margin:4px 0 18px">'
                  f'<img src="{thumb}" width="504" alt="Odcinek: {tytul}" style="display:block;width:100%;max-width:504px;height:auto;border-radius:10px;border:0">'
                  f'<span style="display:block;font-weight:bold;font-size:16px;margin-top:8px">▶ {tytul}</span></a>')
    if m["przycisk"]:
        t, u = m["przycisk"]
        extra += (f'<p style="margin:6px 0 22px"><a href="{u}" style="background:#ffc629;color:#0b0b0b;text-decoration:none;'
                  f'font-weight:bold;padding:14px 26px;border-radius:10px;display:inline-block;font-size:17px">{t}</a></p>')
    return f"""<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{m['temat']}</title></head>
<body style="margin:0;background:#f4f1ea;font-family:Arial,Helvetica,sans-serif;color:#111">
<div style="display:none;max-height:0;overflow:hidden">{m['podglad']}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f4f1ea;padding:24px 0"><tr><td align="center">
<table role="presentation" width="560" cellpadding="0" cellspacing="0" style="width:100%;max-width:560px;background:#ffffff;border-radius:12px;overflow:hidden">
<tr><td><img src="{img}" width="560" alt="{m['alt']}" style="display:block;width:100%;max-width:560px;height:auto;border:0"></td></tr>
<tr><td style="padding:28px;font-size:18px;line-height:1.6">
<p style="margin:0 0 16px">{powitanie}</p>
{p}{extra}
<p style="margin:0 0 4px">Trzymam kciuki,<br><b>Marek Środziński</b><br>podcast KTO TY JESTEŚ? · <a href="https://ktotyjestes.eu" style="color:#111">ktotyjestes.eu</a></p>
</td></tr>
<tr><td style="padding:16px 28px 24px;font-size:13px;line-height:1.55;color:#444;border-top:1px solid #eee">
<b>W sytuacji zagrożenia życia dzwoń pod 112.</b> Telefon zaufania dla dorosłych: 116 123.<br>
Dostajesz tę wiadomość, bo pobrałeś poradnik „Pierwsze 30 dni bez alkoholu” na ktotyjestes.eu. Materiały mają charakter psychoedukacyjny i nie zastępują lekarza.
Administrator danych: Marek Środziński, kontakt@ktotyjestes.eu. <a href="https://ktotyjestes.eu/polityka-prywatnosci/" style="color:#444">Polityka prywatności</a>.<br>
<a href="{wypisz}" style="color:#444">Wypisz się z listy</a> – jednym kliknięciem, bez tłumaczenia.
</td></tr></table></td></tr></table></body></html>"""

if __name__ == "__main__":
    import os
    os.makedirs("/home/claude/maile/html", exist_ok=True)
    for i, m in enumerate(MAILE, 1):
        open(f"/home/claude/maile/html/mail{i}.html", "w", encoding="utf-8").write(mail_html(m))
    # podgląd wszystkich pięciu na jednej stronie
    czesci = []
    for i, m in enumerate(MAILE, 1):
        kiedy = "zaraz po potwierdzeniu zapisu" if m["dzien"] == 0 else f"{m['dzien']}. dzień po zapisie"
        czesci.append(f'<div style="max-width:560px;margin:30px auto 8px;font:bold 20px Arial;color:#111">Mail {i} z 5 · {kiedy}<br>'
                      f'<span style="font-weight:normal;font-size:17px">Temat: „{m["temat"]}”</span></div>'
                      + mail_html(m, podglad=True).split("<body", 1)[1].split(">", 1)[1].rsplit("</body>", 1)[0])
    open("/home/claude/maile/Maile-powitalne-podglad.html", "w", encoding="utf-8").write(
        '<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Maile powitalne – podgląd</title></head><body style="margin:0;background:#f4f1ea">'
        '<h1 style="max-width:560px;margin:24px auto 0;font:bold 26px Arial;color:#111;padding:0 12px">Seria powitalna: 5 maili po pobraniu poradnika</h1>'
        + "".join(czesci) + "</body></html>")
    print("ok")
