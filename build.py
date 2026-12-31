#!/usr/bin/env python3
"""Generator statycznej strony ktotyjestes.eu.
Edytuj treść tutaj, uruchom `python3 build.py`, a gotowe pliki trafią do ./site.
"""
import json, os, datetime, html, re

OUT = os.path.join(os.path.dirname(__file__), "www")
DOMAIN = "https://ktotyjestes.eu"
YT = "https://www.youtube.com/@ktotyjesteseu"

# ---- USTAWIENIA DO UZUPEŁNIENIA ------------------------------------------
CAL_LINK = "ktotyjestes/rozmowa-15-min"                             # np. "ktotyjestes/rozmowa-15-min" z Cal.com (puste = przyciski prowadzą do #zapisy)
BOOKING_URL = "/jak-pracuje/#zapisy"
EMAIL = "kontakt@ktotyjestes.eu"                                # np. kontakt@ktotyjestes.eu
PHONE = "+48 456 759 584"                 # telefon i WhatsApp
WHATSAPP = "48456759584"                  # numer do linku wa.me (bez plusa i spacji)
LOGO = "/assets/img/logo-112.png"
SOCIAL = {
    "YouTube": YT,
    "Facebook": "https://www.facebook.com/ktotyjestes.eu",
    "Instagram": "https://www.instagram.com/ktotyjesteseu",
    "TikTok": "https://www.tiktok.com/@ktotyjestes.eu",
    "Spotify": "https://open.spotify.com/show/6BpLZTTZBNxmoYYwVRCvNo",
}

import hashlib
def _ver(rel):
    try:
        with open(os.path.join(OUT, rel), "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return datetime.date.today().strftime("%Y%m%d")
CSS_V = _ver("assets/style.css")
JS_V = _ver("assets/main.js")

ICONS = {
    "Spotify": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm4.6 14.4a.6.6 0 0 1-.9.2c-2.4-1.5-5.4-1.8-9-1a.6.6 0 1 1-.3-1.2c3.9-.9 7.2-.5 9.9 1.1.3.2.4.6.3.9zm1.2-2.7a.8.8 0 0 1-1.1.3c-2.7-1.7-6.9-2.2-10.2-1.2a.8.8 0 1 1-.4-1.5c3.7-1.1 8.4-.6 11.5 1.3.4.2.5.7.2 1.1zm.1-2.8C14.7 9 9.4 8.8 6.3 9.7a.9.9 0 1 1-.5-1.8c3.5-1.1 9.4-.9 13.1 1.3a.9.9 0 0 1-1 1.7z"/></svg>',
    "YouTube": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4" fill="currentColor"/><path d="M10 9l5 3-5 3z" fill="#0b0b0b"/></svg>',
    "Facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.2H7.3V14h2.8v8z"/></svg>',
    "Instagram": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor" stroke="none"/></svg>',
    "TikTok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.6 3c.3 2.3 1.7 3.8 4 4v3.1c-1.5.1-2.8-.4-4-1.2v6.3c0 3.5-2.6 5.8-5.8 5.8S5 18.7 5 15.3c0-3.6 3-6.2 6.6-5.7v3.3c-1.6-.4-3.3.6-3.3 2.4 0 1.5 1.1 2.5 2.5 2.5 1.6 0 2.6-1.1 2.6-2.8V3z"/></svg>',
}
# --------------------------------------------------------------------------

NAV = [
    ("/alkohol/", "Alkohol"),
    ("/benzodiazepiny/", "Leki uspokajające"),
    ("/depresja/", "Depresja"),
    ("/dda/", "DDA"),
    ("/dla-bliskich/", "Dla bliskich"),
    ("/jak-pracuje/", "Jak pracuję"),
    ("/o-mnie/", "O mnie"),
]

def yt_search(q):
    from urllib.parse import quote
    return f"{YT}/search?query={quote(q)}"

def yt_thumb(vid):
    """Miniatura odcinka z własnego serwera (pobierana przy budowie); gdy się nie da – z YouTube."""
    rel = f"assets/yt/{vid}.jpg"; path = os.path.join(OUT, rel)
    if not os.path.exists(path):
        try:
            import urllib.request
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with urllib.request.urlopen(f"https://i.ytimg.com/vi/{vid}/mqdefault.jpg", timeout=8) as f:
                open(path, "wb").write(f.read())
        except Exception:
            return f"https://i.ytimg.com/vi/{vid}/mqdefault.jpg"
    return "/" + rel

def book(label="Umów bezpłatną rozmowę", cls="btn"):
    return f'<a class="{cls}" href="{BOOKING_URL}">{label}</a>'

CAL_SCRIPT = """<script>(function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if(typeof namespace === "string"){cal.ns[namespace] = cal.ns[namespace] || api;p(cal.ns[namespace], ar);p(cal, ["initNamespace", namespace]);} else p(cal, ar); return;} p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");
Cal("init", {origin:"https://cal.com"});
Cal("ui", {theme:"dark", cssVarsPerTheme:{dark:{"cal-brand":"#ffc629"}}, hideEventTypeDetails:false});
</script>"""

def fetch_latest(limit=3):
    """Pobiera 3 najnowsze odcinki (bez Shorts) z kanału RSS w chwili budowania strony.
    Na serwerze i tak odświeża je co godzinę skrypt odcinki.php."""
    import urllib.request, xml.etree.ElementTree as ET
    url = "https://www.youtube.com/feeds/videos.xml?channel_id=UCNusieepc7t_GyHy7hBfenw"
    try:
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ktotyjestes.eu"}), timeout=8).read()
    except Exception:
        return []
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}
    out = []
    for e in ET.fromstring(data).findall("a:entry", ns):
        link = e.find("a:link", ns)
        if link is not None and "/shorts/" in link.get("href", ""):
            continue
        vid = e.findtext("yt:videoId", "", ns)
        desc = (e.findtext("m:group/m:description", "", ns) or "")
        out.append({"id": vid, "title": e.findtext("a:title", "", ns), "published": e.findtext("a:published", "", ns), "description": desc})
        if len(out) >= limit:
            break
    return out

MONTHS = ["stycznia","lutego","marca","kwietnia","maja","czerwca","lipca","sierpnia","września","października","listopada","grudnia"]

def latest_cards():
    import re as _re
    eps = fetch_latest()
    if not eps:  # brak połączenia przy budowaniu – karty zastępcze, które skrypt zaraz podmieni
        return "".join(
            f'<a class="ep ep-wait" href="{YT}/videos" rel="noopener"><div class="thumb"><span class="play">▶</span></div>'
            f'<div class="body"><h3>Najnowszy odcinek</h3><p>Wczytuję najnowsze odcinki z kanału KTO TY JESTEŚ?…</p></div></a>' for _ in range(3))
    cards = []
    for v in eps:
        d = _re.sub(r"https?://\S+", "", v["description"]).strip()
        d = (d[:140].rsplit(" ", 1)[0] + "…") if len(d) > 140 else d
        y, m, dd = v["published"][:10].split("-")
        cards.append(
            f'<a class="ep" href="https://www.youtube.com/watch?v={v["id"]}" rel="noopener"><div class="thumb">'
            f'<img src="{yt_thumb(v["id"])}" alt="" loading="lazy" width="320" height="180"><span class="play" aria-hidden="true">▶</span></div>'
            f'<div class="body"><h3>{html.escape(v["title"])}</h3><p>{html.escape(d)}</p>'
            f'<time datetime="{v["published"]}">{int(dd)} {MONTHS[int(m)-1]} {y}</time></div></a>')
    return "".join(cards)

VIDEOS = {
    "AsCLTkM6bQg": ("Jak przestać CHCIEĆ pić?", "93 tys."),
    "HJQ9u3gkfZI": ("Pierwszy rok bez alkoholu – co się zmieni?", "48 tys."),
    "-q_V_2Gs8Mk": ("Odstawić alkohol – i co dalej?", "33 tys."),
    "8yvXhHhE3lk": ("Dlaczego nie mogę przestać pić? Głód alkoholowy", "10 tys."),
    "T5L1AtYrNKc": ("Czy jestem alkoholikiem? Diagnoza", "6,6 tys."),
    "xZNmkZQ0JbM": ("Benzodiazepiny – uzależnienie na receptę", "12 tys."),
    "9crGaUYsWm4": ("Jak odstawić benzo? Poradnik bez ściemy", "3,5 tys."),
    "J4l-YFJLg5Y": ("Co pomaga rzucić benzodiazepiny? Moja droga", "7,4 tys."),
    "-GBQC_PhWtM": ("Jak wygląda depresja i dlaczego warto działać?", "643"),
    "Ln_epBZff-E": ("Dlaczego wściekasz się o bzdury? Ukryte dno męskiej złości", "312"),
    "xTRP7-LsJ7w": ("Pokolenie lęku – depresja, fobia społeczna, zagubienie", "418"),
    "3-bq2lgvuuc": ("Syndrom DDA – dorosłe dziecko alkoholika", "1,6 tys."),
    "kXcO_l0wW1k": ("Bohater rodziny – rola DDA", "2,1 tys."),
    "Zm_SEvI_qtc": ("Jaka jest najtrudniejsza rola DDA? Kozioł ofiarny", "2,6 tys."),
    "7dTnIV9nr0c": ("Współuzależnienie – w nietrzeźwym domu", "2,2 tys."),
    "fIQm630S2MY": ("Mogę przestać pić, kiedy chcę – próby kontrolowania picia", "3,8 tys."),
    "MK9YBX7vDrs": ("W świecie iluzji i zaprzeczeń – mechanizmy uzależnień", "5,1 tys."),
    "F0Sbr1xoqYs": ("Samotny wilk też potrzebuje stada", "1,4 tys."),
    "9w0wRMKHNgA": ("Zakaz reklamowania alkoholu. Serio?", "392"),
    "S3PJThI1_3I": ("Najtrudniejszy czas dla uzależnionych: święta i sylwester", "1,8 tys."),
    "XRoxPSYxWAM": ("Sylwester bez alkoholu – jak przetrwać tę noc trzeźwo? Plan krok po kroku", ""),
}

def video_cards(ids):
    return "".join(
        f'<a class="ep" href="https://www.youtube.com/watch?v={i}" rel="noopener"><div class="thumb">'
        f'<img src="{yt_thumb(i)}" alt="" loading="lazy" width="320" height="180"><span class="play" aria-hidden="true">▶</span></div>'
        f'<div class="body"><h3>{html.escape(VIDEOS[i][0])}</h3><time>{VIDEOS[i][1]} wyświetleń</time></div></a>' for i in ids)

def topic_videos(ids, query, label):
    return f"""<section aria-label="Odcinki na ten temat"><div class="wrap">
<p class="kicker">Podcast KTO TY JESTEŚ?</p>
<h2>{label}</h2>
<div class="eps">{video_cards(ids)}</div>
<div class="btns"><a class="btn btn-ghost" href="{yt_search(query)}" rel="noopener">Więcej odcinków na YouTube</a></div>
</div></section>"""

def contact_line():
    parts = []
    if EMAIL: parts.append(f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    if PHONE: parts.append(f'tel. <a href="tel:{PHONE.replace(" ", "")}">{PHONE}</a>')
    if WHATSAPP: parts.append(f'<a href="https://wa.me/{WHATSAPP}" rel="noopener">WhatsApp</a>')
    return " · ".join(parts) if parts else "<em>(tu pojawi się e-mail i telefon)</em>"

def logo_html():
    if LOGO:
        return f'<img src="{LOGO}" alt="" width="56" height="56"><span class="logo-text">KTO TY JESTEŚ<span>?</span></span>'
    return '<span class="logo-text">KTO TY JESTEŚ<span>?</span></span>'

CRISIS_BAR = ('<div class="crisis-bar"><div class="wrap">W kryzysie lub myślach samobójczych dzwoń: '
              '<a href="tel:112">112</a> · telefon zaufania dla dorosłych <a href="tel:116123">116 123</a></div></div>')

def page(path, title, description, body, schema=None, active=None, noindex=False, image=None):
    canonical = DOMAIN + path
    nav = "".join(
        f'<a href="{href}"{" aria-current=page" if href == active else ""}>{label}</a>' for href, label in NAV
    )
    social = "".join(f'<li><a class="soc" href="{u}" rel="noopener" target="_blank" aria-label="{n} – KTO TY JESTEŚ?" title="{n}">{ICONS.get(n, n)}</a></li>' for n, u in SOCIAL.items() if u)
    schemas = [SITE_SCHEMA] + (schema or [])
    ld = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas
    )
    doc = f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{'<meta name="business-profile-verification" content="4ihT95tqCWK-TUH7RqiRwICRWihY21GGYpkMwqlSf4Q">' if path == "/" else ""}
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
{"<meta name=robots content=noindex>" if noindex else f'<link rel="canonical" href="{canonical}">'}
<meta name="theme-color" content="#0b0b0b"><meta name="color-scheme" content="dark"><meta name="darkreader-lock">
<meta property="og:type" content="website">
<meta property="og:locale" content="pl_PL">
<meta property="og:site_name" content="KTO TY JESTEŚ?">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{image or DOMAIN + "/assets/img/og.jpg"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/anton-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/anton-latin-ext-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/source-sans-3-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">
<link rel="icon" href="/assets/img/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
{ld}
</head>
<body>
<a class="skip" href="#tresc">Przejdź do treści</a>
{CRISIS_BAR}
<header class="site-head">
  <div class="wrap head-row">
    <a class="logo" href="/" aria-label="KTO TY JESTEŚ? – strona główna">{logo_html()}</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Główne menu">{nav}{book("Bezpłatna rozmowa")}</nav>
  </div>
</header>
<main id="tresc">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img src="/assets/img/logo.png" alt="Logo KTO TY JESTEŚ? – Marek Środziński" width="140" height="140" loading="lazy" style="margin-bottom:1rem">
        <p>Marek Środziński · wsparcie w wychodzeniu z uzależnień, depresji i kryzysu. Szczecin i online.</p>
        <p>{contact_line()}</p>
      </div>
      <div><h3>Tematy</h3><ul class="foot-links">{"".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV[:5])}<li><a href="/grupa-wsparcia/">Grupa wsparcia</a></li><li><a href="/blog/">Blog</a></li><li><a href="/jak-pracuje/#pytania">Częste pytania</a></li></ul></div>
      <div><h3>Obserwuj</h3><ul class="socials">{social}</ul></div>
    </div>
    <p class="legal">Spotkania to wsparcie i psychoedukacja, nie leczenie ani psychoterapia. Nie zastępują pomocy lekarza.
    Leczenie uzależnień w Polsce jest dostępne bezpłatnie w ramach NFZ.
    W sytuacji zagrożenia życia dzwoń pod 112. · <a href="/polityka-prywatnosci/">Polityka prywatności</a> · © {datetime.date.today().year} Marek Środziński</p>
  </div>
</footer>
<script src="/assets/main.js?v={JS_V}" defer></script>
{CAL_SCRIPT if (CAL_LINK and 'id="kalendarz"' in body) else ""}
</body>
</html>
"""
    target = os.path.join(OUT, path.strip("/"), "index.html") if path != "/404" else os.path.join(OUT, "404.html")
    if path == "/":
        target = os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(doc)
    return path

PERSON = {
    "@type": "Person",
    "@id": DOMAIN + "/#marek",
    "name": "Marek Środziński",
    "jobTitle": "Terapeuta środowiskowy, twórca podcastu KTO TY JESTEŚ?",
    "url": DOMAIN + "/o-mnie/",
    "image": DOMAIN + "/assets/img/marek-portret.jpg",
    "knowsAbout": ["uzależnienie od alkoholu", "benzodiazepiny", "DDA", "depresja", "trzeźwienie"],
    "sameAs": [u for u in SOCIAL.values() if u],
    "telephone": PHONE,
}
SITE_SCHEMA = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "@id": DOMAIN + "/#site", "url": DOMAIN + "/", "name": "KTO TY JESTEŚ?", "inLanguage": "pl-PL", "publisher": {"@id": DOMAIN + "/#marek"}},
        PERSON,
        {"@type": "ProfessionalService", "@id": DOMAIN + "/#usluga", "name": "KTO TY JESTEŚ? – Marek Środziński",
         "url": DOMAIN + "/", "provider": {"@id": DOMAIN + "/#marek"},
         "areaServed": [{"@type": "City", "name": "Szczecin"}, {"@type": "Country", "name": "Polska"}],
         "description": "Wsparcie i psychoedukacja dla osób wychodzących z uzależnienia od alkoholu i leków uspokajających, w depresji i kryzysie, oraz dla ich bliskich. Szczecin i online."},
    ],
}

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

def crumbs(name):
    return f'<p class="crumbs"><a href="/">Strona główna</a> › {name}</p>'

def breadcrumb_schema(path, name):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Strona główna", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": DOMAIN + path}]}

CTA = f"""<section class="alt"><div class="wrap narrow">
<h2>Zrób pierwszy krok</h2>
<p class="lead">Zacznij od bezpłatnej, 15-minutowej rozmowy przez telefon. Opowiadasz w skrócie, co się dzieje, a ja mówię, jak mogę pomóc – albo gdzie lepiej szukać pomocy.</p>
<div class="btns">{book("Umów bezpłatną rozmowę (15 min)")}<a class="btn btn-ghost" href="/jak-pracuje/">Jak pracuję</a></div>
<div class="note" style="margin-top:2rem"><strong>Darmowy poradnik „Pierwsze 30 dni bez alkoholu”</strong> z dzienniczkiem głodu alkoholowego – co dzieje się w głowie i w ciele, jak przejść przez głód i co robić, gdy się potkniesz. <a href="/poradnik/">Pobierz poradnik →</a></div>
<p style="margin-top:1.2rem"><strong>Licznik trzeźwości:</strong> policz, ile dni jesteś wolny i ile pieniędzy zostało w kieszeni. <a href="/licznik-trzezwosci/">Policz swoje dni →</a><br><strong>Test:</strong> czy moje picie to już problem? 13 pytań, wynik od razu. <a href="/czy-moje-picie-to-problem/">Zrób test →</a></p>
</div></section>"""

def topic(path, name, title, desc, h1, lead, sections, faq, yt_query, yt_label, vids=None):
    body = f"""<section class="hero"><div class="wrap narrow">
{crumbs(name)}
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="btns">{book("Bezpłatna rozmowa (15 min)")}<a class="btn btn-ghost" href="{yt_search(yt_query)}" rel="noopener">{yt_label}</a></div>
</div></section>
<section class="alt"><div class="wrap narrow article">
{sections}
</div></section>
{topic_videos(vids, yt_query, "Posłuchaj, zanim się zapiszesz") if vids else ""}
<section class="alt"><div class="wrap narrow">
<h2>Najczęstsze pytania</h2>
{faq_html(faq)}
</div></section>
{CTA}"""
    page(path, title, desc, body, [faq_schema(faq), breadcrumb_schema(path, name)], active=path)

# ---------------------------------------------------------------- BANER PRZEWODNIKA (strona główna, dla bliskich)
PRZEWODNIK_BANER = """<section aria-label="Nowość: przewodnik dla rodziny" style="padding:2rem 0"><div class="wrap">
<a href="/pije-i-nie-chce-sie-leczyc/" style="display:flex;gap:1.5rem;align-items:center;flex-wrap:wrap;text-decoration:none;color:inherit;border:1px solid #e0a800;border-radius:16px;padding:1.2rem 1.4rem;background:linear-gradient(135deg,rgba(224,168,0,.14),rgba(224,168,0,.02) 60%)">
<img src="/grafiki/ebook/okladka-mala.webp" alt="Okładka przewodnika Pije i nie chce się leczyć. Co może zrobić rodzina" width="480" height="679" loading="lazy" style="width:120px;height:auto;flex:none;box-shadow:0 10px 30px rgba(0,0,0,.6)">
<span style="flex:1 1 240px;display:block"><span class="kicker" style="display:block">Nowość · już dostępny</span>
<strong style="display:block;font-size:1.45rem;line-height:1.25;margin:.3rem 0 .4rem">Pije i nie chce się leczyć. Co może zrobić rodzina</strong>
<span style="display:block;opacity:.9">Przewodnik psychoedukacyjny dla bliskich osoby pijącej: jak rozmawiać, stawiać granice i chronić siebie. 68 stron, gotowe zdania do trudnych rozmów.</span>
<span class="btn" style="margin-top:.9rem;display:inline-block">Zobacz przewodnik</span></span></a>
</div></section>
"""

# ---------------------------------------------------------------- STRONA GŁÓWNA
def zapis_form():
    return f"""<form id="zapis-form" class="zapis" novalidate>
<p><label for="z-email"><strong>Adres e-mail</strong></label><br><input id="z-email" name="email" type="email" autocomplete="email" required style="width:100%;max-width:420px;font-size:1.1rem;padding:.7rem;border-radius:10px;border:2px solid #3a3a3a;background:#151515;color:#f4f1ea"></p>
<p><label for="z-imie">Imię (nieobowiązkowo)</label><br><input id="z-imie" name="imie" type="text" autocomplete="given-name" maxlength="40" style="width:100%;max-width:420px;font-size:1.1rem;padding:.7rem;border-radius:10px;border:2px solid #3a3a3a;background:#151515;color:#f4f1ea"></p>
<p style="position:absolute;left:-5000px" aria-hidden="true"><input name="strona" tabindex="-1" autocomplete="off"></p>
<p><label style="display:flex;gap:.6rem;align-items:flex-start"><input type="checkbox" name="zgoda" value="tak" required style="width:1.4rem;height:1.4rem;margin-top:.2rem;flex:none"> <span>Zgadzam się na przesłanie poradnika na mój e-mail oraz na rzadkie wiadomości od Marka Środzińskiego o nowych materiałach i grupie wsparcia. Zgodę mogę wycofać w każdej chwili. Szczegóły w <a href="/polityka-prywatnosci/">polityce prywatności</a>.</span></label></p>
<p><button class="btn" type="submit">Wyślij mi poradnik</button></p>
<p id="zapis-msg" role="status" aria-live="polite" style="font-weight:700"></p>
</form>
<p class="small">Po zapisie dostaniesz maila z linkiem potwierdzającym. Dopiero po kliknięciu w link zapiszę Twój adres i pobierzesz poradnik. Nie wysyłam spamu i nie przekazuję adresów nikomu.</p>
<div class="note">Poradnik ma charakter psychoedukacyjny i nie zastępuje lekarza ani leczenia uzależnień. W zagrożeniu życia dzwoń pod 112. Telefon zaufania dla dorosłych: 116 123.</div>
<script>
document.getElementById("zapis-form").addEventListener("submit", function(e){{
  e.preventDefault(); var f=this, m=document.getElementById("zapis-msg"), b=f.querySelector("button");
  if(!f.email.value || f.email.value.indexOf("@")<1){{ m.textContent="Wpisz poprawny adres e-mail."; f.email.focus(); return; }}
  if(!f.zgoda.checked){{ m.textContent="Zaznacz zgodę, żebym mógł wysłać Ci poradnik."; return; }}
  b.disabled=true; m.textContent="Wysyłam…";
  fetch("/zapis.php",{{method:"POST",body:new FormData(f)}}).then(function(r){{return r.json();}}).then(function(d){{
    m.textContent=d.msg; if(d.ok){{ f.reset(); }} b.disabled=false;
  }}).catch(function(){{ m.textContent="Coś poszło nie tak. Spróbuj ponownie za chwilę."; b.disabled=false; }});
}});
</script>"""

home = f"""<section class="hero"><div class="wrap">
<p class="kicker">Szczecin i online · Marek Środziński</p>
<h1>Wyjdź z nałogu.<br><em>Odzyskaj siebie.</em></h1>
<p class="lead">Pomagam ludziom wyjść z alkoholu i leków uspokajających, przejść przez depresję i kryzys. Wiem, jak to jest, bo sam przez to przeszedłem: od stycznia 2020 roku jestem trzeźwy, mam za sobą odstawienie benzodiazepin.</p>
<div class="btns">{book("Umów bezpłatną rozmowę (15 min)")}</div>
<ul class="trust"><li>Trzeźwy od 2020 roku</li><li>Ponad 500 tys. wyświetleń podcastu</li><li>Terapeuta środowiskowy</li><li>Licencjat z psychologii, studia magisterskie z psychologii klinicznej w toku</li></ul>
</div></section>

{PRZEWODNIK_BANER.replace('<img src="/grafiki/ebook/okladka-mala.webp" alt="Okładka przewodnika Pije i nie chce się leczyć. Co może zrobić rodzina" width="480" height="679" loading="lazy" style="width:120px;height:auto;flex:none;box-shadow:0 10px 30px rgba(0,0,0,.6)">', '<img src="/grafiki/ebook/ksiazka-scena.webp" alt="Przewodnik Pije i nie chce się leczyć. Co może zrobić rodzina – książka na tle otwartej książki" width="1200" height="780" loading="lazy" style="display:block;max-width:640px;width:100%;height:auto;margin:0 auto;mix-blend-mode:lighten">').replace('style="display:flex;gap:1.5rem;align-items:center;flex-wrap:wrap;', 'style="display:flex;flex-direction:column;gap:1rem;align-items:stretch;').replace('<span style="flex:1 1 240px;display:block">', '<span style="display:block;max-width:640px;margin:0 auto">')}
<section class="alt" aria-labelledby="problemy"><div class="wrap">
<p class="kicker">W czym pomagam</p>
<h2 id="problemy">Z czym przychodzą do mnie ludzie</h2>
<div class="grid">
<a class="card" href="/alkohol/"><h3>Alkohol</h3><p>Chcesz przestać pić, a ciągle wracasz. Albo już nie pijesz i nie wiesz, jak przetrwać pierwszy rok.</p><span class="more">Wyjście z alkoholu →</span></a>
<a class="card" href="/benzodiazepiny/"><h3>Leki uspokajające</h3><p>Benzodiazepiny miały pomóc na chwilę, a zostały na lata. Chcesz je bezpiecznie odstawić.</p><span class="more">Benzodiazepiny →</span></a>
<a class="card" href="/depresja/"><h3>Depresja i kryzys</h3><p>Nic nie cieszy, złość, zmęczenie, pustka. Facet ma być twardy, więc nikomu nie mówisz.</p><span class="more">Depresja →</span></a>
<a class="card" href="/dda/"><h3>DDA</h3><p>Dorastałeś w domu, w którym ktoś pił. Dziś trudno ci ufać, odpoczywać i być blisko.</p><span class="more">Dorosłe Dzieci Alkoholików →</span></a>
<a class="card" href="/dla-bliskich/"><h3>Dla bliskich</h3><p>Pije mąż, syn albo ojciec. Próbowałaś już wszystkiego i nie wiesz, co dalej.</p><span class="more">Pomoc dla rodziny →</span></a>
<a class="card" href="/grupa-wsparcia/"><h3>Grupa wsparcia</h3><p>Mała grupa mężczyzn w pierwszym roku trzeźwości. Raz w tygodniu, online.</p><span class="more">Grupa wsparcia →</span></a>
</div></div></section>

<section aria-labelledby="sprawdz-h"><div class="wrap">
<p class="kicker">Za darmo i anonimowo</p>
<h2 id="sprawdz-h">Sprawdź, gdzie jesteś</h2>
<div class="eps" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<a class="ep" style="display:block" href="/czy-moje-picie-to-problem/"><div class="thumb" style="aspect-ratio:1200/630;margin:0;border-radius:0"><img src="/grafiki/test-picie.jpg" alt="" loading="lazy" width="1200" height="630" style="aspect-ratio:1200/630"></div><div class="body"><h3 style="font-size:1.4rem">Czy moje picie to już problem?</h3><p>13 pytań, wynik od razu. Nikt nie zobaczy Twoich odpowiedzi.</p></div></a>
<a class="ep" style="display:block" href="/licznik-trzezwosci/"><div class="thumb" style="aspect-ratio:1200/630;margin:0;border-radius:0"><img src="/grafiki/licznik-trzezwosci.jpg" alt="" loading="lazy" width="1200" height="630" style="aspect-ratio:1200/630"></div><div class="body"><h3 style="font-size:1.4rem">Licznik trzeźwości</h3><p>Ile dni bez nałogu i ile pieniędzy zostało w kieszeni. Z grafiką do udostępnienia.</p></div></a>
</div></div></section>

<section aria-labelledby="poradnik-h"><div class="wrap narrow">
<div style="display:flex;gap:2rem;flex-wrap:wrap;align-items:flex-start">
<a href="/poradnik/" class="okladka-link"><picture><source srcset="/grafiki/poradnik-ksiazka.webp" type="image/webp"><img class="okladka okladka-3d" src="/grafiki/poradnik-ksiazka.png" alt="Poradnik Pierwsze 30 dni bez alkoholu – Marek Środziński" loading="lazy" width="720" height="940"></picture></a>
<div style="flex:1;min-width:260px">
<p class="kicker">Darmowy poradnik PDF</p>
<h2 id="poradnik-h" style="margin-top:0">Pierwsze 30 dni bez alkoholu</h2>
<p>Co dzieje się w głowie i w ciele, gdy przestajesz pić. Plan na chwilę głodu w 7 krokach. Co zrobić, gdy się potkniesz. I <strong>dzienniczek głodu</strong> do wydrukowania, który pokaże, co naprawdę uruchamia chęć picia.</p>
<p>12 stron konkretów, za darmo.</p>
<div class="btns"><a class="btn" href="/poradnik/">Pobierz darmowy poradnik</a></div>
</div></div>
</div></section>
<section id="odcinki-sekcja" aria-labelledby="odcinki-h"><div class="wrap">
<p class="kicker">Podcast KTO TY JESTEŚ? na YouTube</p>
<h2 id="odcinki-h">Odcinki podcastu</h2>
<h3 class="eps-title" style="margin-top:1rem">Najnowsze</h3>
<div class="eps" id="odcinki-nowe" data-typ="nowe" aria-live="polite">
{latest_cards()}
</div>
<h3 class="eps-title">Najczęściej oglądane</h3>
<div class="eps" id="odcinki-popularne" data-typ="popularne" aria-live="polite">
{video_cards(["AsCLTkM6bQg","HJQ9u3gkfZI","-q_V_2Gs8Mk"])}
</div>
<div class="btns"><a class="btn btn-ghost" href="{YT}?sub_confirmation=1" rel="noopener">Subskrybuj kanał</a></div>
</div></section>

<section class="alt about-bg" aria-label="Kim jestem"><div class="wrap">
<div class="narrow">
<p class="kicker">Kim jestem</p>
<h2>Nie mówię zza biurka</h2>
<p>Nazywam się Marek Środziński. Byłem uzależniony od alkoholu, od stycznia 2020 roku jestem trzeźwy. Przeszedłem też odstawienie benzodiazepin. Wiem, jak wygląda głód, wstyd i pierwszy rok bez picia.</p>
<p>Do tego doświadczenia dołożyłem wiedzę: jestem certyfikowanym terapeutą środowiskowym, mam szkolenia z pracy z osobami uzależnionymi od alkoholu i z DDA, mam licencjat z psychologii i jestem w trakcie studiów magisterskich z psychologii klinicznej.</p>
<div class="btns"><a class="btn btn-ghost" href="/o-mnie/">Moja historia i kompetencje</a></div>
</div>
</div></section>

<section><div class="wrap">
<p class="kicker">Jak zacząć</p>
<h2>Trzy kroki</h2>
<ol class="steps">
<li><h3>Zapisz się</h3><p>Wybierasz termin bezpłatnej, 15-minutowej rozmowy. Potwierdzenie przychodzi od razu na maila.</p></li>
<li><h3>Porozmawiajmy</h3><p>Dzwonię do ciebie o umówionej godzinie. Mówisz, co się dzieje – bez oceniania i bez gotowych formułek.</p></li>
<li><h3>Ustalamy plan</h3><p>Spotkania ze mną, grupa, a jeśli trzeba – lekarz albo ośrodek leczenia. Pomogę ci go znaleźć.</p></li>
</ol>
<div class="btns">{book("Umów bezpłatną rozmowę (15 min)")}</div>
</div></section>

<section class="alt"><div class="wrap narrow">
<div class="crisis"><h2>Jeśli jest naprawdę źle</h2>
<p>Gdy myślisz o odebraniu sobie życia albo komuś grozi niebezpieczeństwo, nie czekaj na nasze spotkanie. Dzwoń pod <a href="tel:112">112</a> albo do telefonu zaufania dla dorosłych <a href="tel:116123">116 123</a>. Przy silnych objawach odstawienia alkoholu lub leków (drgawki, splątanie, omamy) jedź na SOR.</p></div>
</div></section>
"""
page("/", "Pomoc w wyjściu z alkoholu i leków | KTO TY JESTEŚ?",
     "Wsparcie w wychodzeniu z alkoholu i benzodiazepin, w depresji i kryzysie. Marek Środziński – trzeźwy od 2020, podcast KTO TY JESTEŚ?. Szczecin i online.",
     home)

# ---------------------------------------------------------------- ALKOHOL
topic("/alkohol/", "Alkohol",
      "Jak przestać pić? Wsparcie – Szczecin i online",
      "Chcesz przestać pić albo przetrwać pierwszy rok trzeźwości? Wsparcie od kogoś, kto jest trzeźwy od 2020 roku. Szczecin i online.",
      "Jak przestać pić <em style='color:var(--accent);font-style:normal'>i nie wracać</em>",
      "Obiecujesz sobie, że od poniedziałku. Wytrzymujesz kilka dni, a potem wszystko wraca. Znam to z własnego życia – od stycznia 2020 roku nie piję. Pomagam przejść tę drogę krok po kroku.",
      """<h2>Po czym poznać, że picie wymyka się spod kontroli</h2>
<ul>
<li>Pijesz więcej albo dłużej, niż planowałeś.</li>
<li>Próbujesz ograniczyć i nie wychodzi.</li>
<li>Myślisz o alkoholu, zanim w ogóle zaczniesz pić – to głód alkoholowy.</li>
<li>Rano drżą ci ręce, pocisz się, nie możesz zasnąć bez alkoholu.</li>
<li>Bliscy zwracają uwagę, a ty się złościsz albo ukrywasz picie.</li>
</ul>
<p>Nie musisz spełniać wszystkich punktów, żeby szukać pomocy. Wystarczy, że picie zaczyna ci przeszkadzać.</p>
<div class="note"><strong>Bezpieczeństwo:</strong> jeśli pijesz codziennie od dłuższego czasu, nagłe przerwanie może wywołać groźny zespół abstynencyjny. Zanim przestaniesz, porozmawiaj z lekarzem – czasem potrzebny jest detoks pod opieką medyczną.</div>
<h2>Pierwszy rok trzeźwości</h2>
<p>Odstawienie alkoholu to dopiero początek. Potem przychodzą emocje, które alkohol przez lata zagłuszał: złość, wstyd, nuda, samotność. Do tego weekendy, święta, wesela i znajomi, którzy dalej piją. To właśnie wtedy najłatwiej wrócić.</p>
<h2>Jak mogę pomóc</h2>
<ul>
<li><strong>Spotkania indywidualne</strong> – ustalamy, co cię pcha do picia i co robić, gdy przychodzi głód.</li>
<li><strong>Plan na trudne sytuacje</strong> – imprezy, stres w pracy, kłótnie w domu.</li>
<li><strong><a href="/grupa-wsparcia/">Grupa wsparcia</a></strong> dla mężczyzn w pierwszym roku trzeźwości.</li>
<li><strong>Pomoc w znalezieniu leczenia</strong> – terapia uzależnień w Polsce jest bezpłatna w ramach NFZ. Moje spotkania mogą ją uzupełniać.</li>
</ul>""",
      [("Czy mogę przestać pić sam?", "Część osób przestaje sama, ale większości łatwiej z pomocą: terapii, grupy lub regularnych spotkań. Przy codziennym piciu najpierw porozmawiaj z lekarzem, bo nagłe odstawienie bywa niebezpieczne."),
       ("Czym różnią się spotkania z Tobą od terapii uzależnień?", "Terapię uzależnień prowadzą certyfikowani specjaliści, w Polsce bezpłatnie w ramach NFZ. Ja oferuję wsparcie i psychoedukację: rozmowę z kimś, kto sam przeszedł tę drogę i ma przygotowanie do pracy z osobami uzależnionymi. Jedno nie wyklucza drugiego."),
       ("Czy spotkania mogą być online?", "Tak. Spotykamy się stacjonarnie w Szczecinie albo online – przez Google Meet lub wideo na WhatsAppie."),
       ("Co, jeśli zapiłem po kilku tygodniach trzeźwości?", "Nawrót nie przekreśla tego, co zrobiłeś. Ważne, żeby wrócić jak najszybciej i zrozumieć, co do niego doprowadziło. Na tym też pracujemy.")],
      "alkohol", "Odcinki o alkoholu", ["AsCLTkM6bQg","8yvXhHhE3lk","T5L1AtYrNKc"])

# ---------------------------------------------------------------- BENZODIAZEPINY
topic("/benzodiazepiny/", "Leki uspokajające",
      "Uzależnienie od benzodiazepin – wsparcie przy odstawianiu",
      "Benzodiazepiny miały pomóc na chwilę, a zostały na lata? Wsparcie przy odstawianiu leków uspokajających, razem z lekarzem. Od kogoś, kto sam przez to przeszedł.",
      "Benzodiazepiny: <em style='color:var(--accent);font-style:normal'>uzależnienie na receptę</em>",
      "Lek dostałeś od lekarza, na nerwy albo na sen. Miał być na kilka tygodni, a bierzesz go od lat i boisz się bez niego żyć. Sam przeszedłem odstawienie benzodiazepin. Wiem, jak to wygląda od środka.",
      """<h2>Jak rozpoznać problem</h2>
<ul>
<li>Bierzesz lek dłużej, niż planował lekarz, albo w większych dawkach.</li>
<li>Ta sama dawka działa coraz słabiej.</li>
<li>Gdy się spóźnisz z tabletką, pojawia się lęk, bezsenność, drżenie, kołatanie serca.</li>
<li>Szukasz kolejnych recept u różnych lekarzy.</li>
<li>Łączysz leki z alkoholem, żeby „lepiej zadziałały”.</li>
</ul>
<div class="note"><strong>Najważniejsze:</strong> nie odstawiaj benzodiazepin nagle i na własną rękę. Gwałtowne odstawienie może być groźne dla zdrowia, łącznie z drgawkami. Plan zmniejszania dawki zawsze ustala lekarz – najlepiej psychiatra. Ja nie zmieniam dawek i nie wypowiadam się w sprawie leków – to rola lekarza.</div>
<h2>Jak mogę pomóc</h2>
<p>Odstawianie trwa często tygodnie albo miesiące. Lekarz prowadzi leczenie, a ja pomagam przetrwać to, co dzieje się po drodze:</p>
<ul>
<li>lęk, bezsenność i myśli „nie dam rady bez tabletki”,</li>
<li>sposoby radzenia sobie z napięciem bez leku,</li>
<li>przygotowanie się do rozmowy z lekarzem i pytania, które warto zadać,</li>
<li>wsparcie, gdy objawy odstawienia ciągną się dłużej, niż się spodziewałeś.</li>
</ul>
<p>Współpracuję z psychiatrą, do którego mogę skierować, jeśli nie masz swojego lekarza.</p>
<p>Przeczytaj też: <a href="/benzodiazepiny-historia-przeznaczenie-i-problem-nadmiernego-przepisywania-w-polsce/">Benzodiazepiny – historia, przeznaczenie i problem nadmiernego przepisywania w Polsce</a>.</p>""",
      [("Czy mogę odstawić benzodiazepiny sam, z dnia na dzień?", "Nie. Nagłe odstawienie po dłuższym braniu może być niebezpieczne. Tempo zmniejszania dawki ustala lekarz, a ty możesz mieć wsparcie w tym procesie."),
       ("Jakie leki należą do benzodiazepin?", "To m.in. alprazolam, lorazepam, klonazepam, diazepam czy bromazepam. Podobnie działają tzw. „zetki”, czyli leki nasenne jak zolpidem i zopiklon. Nazwę substancji znajdziesz na opakowaniu."),
       ("Czy prowadzisz detoks?", "Nie. Detoks i zmianę dawek prowadzi lekarz. Ja wspieram cię psychicznie przed, w trakcie i po odstawieniu."),
       ("Czy spotkania mogą być online?", "Tak – osoby odstawiające leki często wolą nie wychodzić z domu. Spotykamy się online z całej Polski – przez Google Meet lub wideo na WhatsAppie – albo stacjonarnie w Szczecinie.")],
      "benzodiazepiny", "Odcinki o benzodiazepinach", ["xZNmkZQ0JbM","9crGaUYsWm4","J4l-YFJLg5Y"])

# ---------------------------------------------------------------- DEPRESJA
topic("/depresja/", "Depresja",
      "Depresja u mężczyzn i kryzys – wsparcie Szczecin, online",
      "Brak sił, złość, pustka, praca ponad siły? Depresja u mężczyzn często nie wygląda jak smutek. Wsparcie w depresji i kryzysie, Szczecin i online.",
      "Depresja <em style='color:var(--accent);font-style:normal'>nie zawsze wygląda jak smutek</em>",
      "U mężczyzn depresja często przychodzi jako złość, zmęczenie, uciekanie w pracę albo alkohol. Na zewnątrz wszystko gra, a w środku jest pusto. Nie musisz z tym zostawać sam.",
      """<h2>Sygnały, których nie warto lekceważyć</h2>
<ul>
<li>Od tygodni nic cię nie cieszy, nawet to, co kiedyś lubiłeś.</li>
<li>Jesteś ciągle zmęczony, źle śpisz albo śpisz za dużo.</li>
<li>Łatwo wybuchasz, wszystko cię drażni.</li>
<li>Coraz częściej sięgasz po alkohol albo leki, żeby „odpuścić”.</li>
<li>Myślisz, że byłoby lepiej, gdyby cię nie było.</li>
</ul>
<div class="crisis"><h3>Myśli samobójcze?</h3><p>Nie czekaj. Dzwoń pod <a href="tel:112">112</a> albo do telefonu zaufania dla dorosłych <a href="tel:116123">116 123</a>. Możesz też pojechać na izbę przyjęć szpitala psychiatrycznego – bez skierowania.</p></div>
<h2>Jak mogę pomóc</h2>
<ul>
<li>Rozmowa bez oceniania – co się dzieje i od kiedy.</li>
<li>Psychoedukacja: czym jest depresja i czemu to nie słabość.</li>
<li>Pomoc w decyzji o wizycie u psychiatry, gdy potrzebne są leki.</li>
<li>Regularne spotkania, które pomagają odbudować rytm dnia, relacje i sens.</li>
</ul>""",
      [("Czy depresję można przejść bez leków?", "To zależy od nasilenia. O lekach decyduje psychiatra. Rozmowa i wsparcie pomagają w każdym przypadku – także razem z leczeniem."),
       ("Czym różnisz się od psychiatry?", "Psychiatra jest lekarzem: diagnozuje i przepisuje leki. Ja oferuję wsparcie i psychoedukację. Gdy widzę taką potrzebę, kieruję do lekarza – współpracuję z psychiatrą."),
       ("Czy depresja i picie mają ze sobą związek?", "Często tak. Alkohol na chwilę przynosi ulgę, ale pogłębia depresję. Dlatego pracuję z obydwoma problemami naraz.")],
      "depresja", "Odcinki o depresji", ["-GBQC_PhWtM","Ln_epBZff-E","xTRP7-LsJ7w"])

# ---------------------------------------------------------------- DDA
topic("/dda/", "DDA",
      "DDA – Dorosłe Dzieci Alkoholików: wsparcie, Szczecin",
      "Dorastałeś w domu, w którym ktoś pił? Trudno ci ufać, odpoczywać, być blisko? Wsparcie dla DDA – Szczecin i online.",
      "DDA: <em style='color:var(--accent);font-style:normal'>dom, który zostaje w tobie</em>",
      "Dzieciństwo w domu z alkoholem uczy czujności, kontroli i milczenia. W dorosłym życiu to, co kiedyś chroniło, zaczyna przeszkadzać – w związku, w pracy, w rodzicielstwie.",
      """<h2>Co często przeżywają Dorosłe Dzieci Alkoholików</h2>
<ul>
<li>Ciągłe napięcie i trudność z odpoczynkiem.</li>
<li>Potrzeba kontroli i lęk przed chaosem.</li>
<li>Trudność z zaufaniem i bliskością.</li>
<li>Poczucie, że musisz być idealny, żeby zasłużyć na akceptację.</li>
<li>Złość albo odcięcie od emocji.</li>
<li>Wejście w związek z osobą uzależnioną albo własny problem z alkoholem.</li>
</ul>
<p>DDA to nie diagnoza ani etykieta. To nazwa doświadczenia, które łączy wiele osób – i z którym da się pracować.</p>
<h2>Jak mogę pomóc</h2>
<ul>
<li>Zrozumienie, jak dom rodzinny wpływa na twoje dzisiejsze reakcje.</li>
<li>Nauka rozpoznawania i wyrażania emocji.</li>
<li>Stawianie granic – także wobec rodziców, którzy dalej piją.</li>
<li>Wsparcie w byciu ojcem albo matką inaczej, niż było u ciebie.</li>
</ul>""",
      [("Czy DDA to choroba?", "Nie. To określenie osób, które dorastały w rodzinie z problemem alkoholowym i odczuwają tego skutki w dorosłym życiu."),
       ("Czy rodzic musiał pić codziennie?", "Nie. Wystarczy, że alkohol rządził życiem domu: awantury, nieprzewidywalność, wstyd, sekrety."),
       ("Czy są bezpłatne grupy dla DDA?", "Tak, działają wspólnoty DDA oparte na programie 12 kroków. Możesz z nich korzystać niezależnie od spotkań ze mną.")],
      "DDA", "Odcinki o DDA", ["3-bq2lgvuuc","kXcO_l0wW1k","Zm_SEvI_qtc"])

# ---------------------------------------------------------------- DLA BLISKICH
topic("/dla-bliskich/", "Dla bliskich",
      "Bliski pije – co możesz zrobić? Pomoc dla rodziny",
      "Pije mąż, syn albo ojciec? Nie da się nikogo zmusić do trzeźwości, ale możesz zadbać o siebie i zwiększyć szansę, że bliski sięgnie po pomoc. Szczecin i online.",
      "Bliski pije. <em style='color:var(--accent);font-style:normal'>Co możesz zrobić?</em>",
      "Prośby, groźby, chowanie butelek, wylewanie alkoholu – wszystko już było. Nie da się nikogo zmusić do trzeźwości. Ale możesz przestać kręcić się wokół jego picia i zadbać o siebie. To często pierwszy moment, w którym coś się zmienia.",
      PRZEWODNIK_BANER.replace('<section aria-label="Nowość: przewodnik dla rodziny" style="padding:2rem 0"><div class="wrap">','<div style="margin:0 0 2rem">').replace('</div></section>','</div>') + """<h2>Co zwykle nie działa</h2>
<ul>
<li>Kontrolowanie, szukanie butelek, liczenie wypitego.</li>
<li>Tłumaczenie bliskiego przed innymi i ukrywanie problemu.</li>
<li>Rozmowy „na poważnie”, gdy jest pod wpływem.</li>
<li>Branie na siebie jego obowiązków i długów.</li>
</ul>
<h2>Co może pomóc</h2>
<ul>
<li>Rozmowa na trzeźwo, spokojnie, o faktach i o tym, co czujesz.</li>
<li>Jasne granice i konsekwencje, których się trzymasz.</li>
<li>Wsparcie dla ciebie – niezależnie od tego, czy on się leczy.</li>
<li>Wiedza o tym, gdzie szukać leczenia, gdy bliski będzie gotowy.</li>
</ul>
<div class="note"><strong>Przemoc to nie „część nałogu”.</strong> Jeśli w domu jest przemoc, dzwoń pod <a href="tel:112">112</a>. Możesz też zadzwonić na Niebieską Linię lub zgłosić się do ośrodka pomocy społecznej.</div>
<h2>Jak mogę pomóc</h2>
<p>Spotykam się z żonami, mężami, rodzicami i dorosłymi dziećmi osób uzależnionych. Byłem po drugiej stronie, więc rozumiem, co przeżywa i osoba pijąca, i jej rodzina.</p>""",
      [("Czy mogę zmusić męża do leczenia?", "Do leczenia odwykowego można w Polsce zobowiązać decyzją sądu, przez gminną komisję rozwiązywania problemów alkoholowych. To długa droga i nie gwarantuje trzeźwości. Dużo zależy od tego, czy osoba sama zechce zmiany."),
       ("Czy to moja wina, że on pije?", "Nie. Uzależnienie to choroba. Nie spowodowałaś jej i nie wyleczysz jej za niego."),
       ("Czy mogę przyjść, jeśli on nie chce?", "Tak. Spotkania są dla ciebie. Często zmiana w zachowaniu rodziny jest pierwszym impulsem dla osoby pijącej.")],
      "rodzina alkoholika", "Odcinki dla bliskich", ["7dTnIV9nr0c","fIQm630S2MY","MK9YBX7vDrs"])

# ---------------------------------------------------------------- GRUPA
grupa = f"""<section class="hero"><div class="wrap narrow">
{crumbs("Grupa wsparcia")}
<p class="kicker">Online · środy 18:00–19:30 · start 3 lutego 2027</p>
<h1>Grupa wsparcia: <em>pierwszy rok trzeźwości</em></h1>
<p class="lead">Mała grupa facetów, którzy nie piją. Osiem spotkań online, w każdą środę o 18:00. Prowadzę ja – trzeźwy od 2020 roku.</p>
<div class="btns">{book("Zapisz się na rozmowę o grupie")}</div>
</div></section>
<section class="alt"><div class="wrap narrow article">
<h2>Dla kogo</h2>
<ul><li>Dla mężczyzn, którzy nie piją od co najmniej 30 dni i chcą utrzymać trzeźwość.</li><li>Dla tych po detoksie lub terapii, którzy boją się, „co teraz”.</li><li>Dla tych, którzy nie chcą iść na mityng we własnym mieście, ale potrzebują ludzi, którzy rozumieją.</li></ul>
<h2>Terminy</h2>
<p>Osiem spotkań w środy, od 18:00 do 19:30, online przez Google Meet:</p>
<ul><li>luty 2027: 3, 10, 17 i 24</li><li>marzec 2027: 3, 10, 17 i 24</li></ul>
<p>Zapisy trwają do wyczerpania miejsc. Start jest w lutym, żeby każdy miał czas spokojnie się zapisać i porozmawiać ze mną przed dołączeniem.</p>
<h2>Tematy spotkań</h2>
<ol><li>Głód i myśli o piciu</li><li>Emocje bez alkoholu</li><li>Żona, dzieci, rodzina</li><li>Praca i stres</li><li>Weekendy, imprezy i święta</li><li>Plan na wypadek nawrotu</li><li>Sens, wartości i wiara – dla chętnych</li><li>Plan na kolejne miesiące</li></ol>
<h2>Zasady</h2>
<ul><li>Zamknięta grupa: od 6 do 8 osób przez cały cykl.</li><li>Poufność – co powiedziane w grupie, zostaje w grupie.</li><li>Przed przyjęciem bezpłatna, 15-minutowa rozmowa.</li><li>Cena: 80 zł za spotkanie. Płacąc z góry za cały cykl, płacisz 544 zł zamiast 640 zł (15% taniej).</li></ul>
<div class="note">Grupa to wsparcie i psychoedukacja, a nie terapia grupowa. Dobrze łączy się z terapią uzależnień i z mityngami AA. Osoby w ostrym kryzysie albo z objawami odstawienia kieruję najpierw do lekarza.</div>
</div></section>
{topic_videos(["HJQ9u3gkfZI","F0Sbr1xoqYs","S3PJThI1_3I"], "trzeźwość", "Odcinki o trzeźwieniu")}
{CTA}"""
page("/grupa-wsparcia/", "Grupa wsparcia online: pierwszy rok trzeźwości",
     "Grupa wsparcia online dla mężczyzn w pierwszym roku bez alkoholu. 8 spotkań w środy o 18:00, start 3 lutego 2027. Prowadzi Marek Środziński.",
     grupa, [breadcrumb_schema("/grupa-wsparcia/", "Grupa wsparcia"),
     {"@context": "https://schema.org", "@type": "Event", "name": "Grupa wsparcia online: pierwszy rok trzeźwości",
      "description": "Zamknięta grupa wsparcia online dla mężczyzn w pierwszym roku bez alkoholu. 8 spotkań w środy 18:00–19:30.",
      "startDate": "2027-02-03T18:00:00+01:00", "endDate": "2027-03-24T19:30:00+01:00",
      "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
      "location": {"@type": "VirtualLocation", "url": "https://ktotyjestes.eu/grupa-wsparcia/"},
      "organizer": {"@type": "Person", "name": "Marek Środziński", "url": "https://ktotyjestes.eu/o-mnie/"},
      "offers": {"@type": "Offer", "price": "544", "priceCurrency": "PLN", "url": "https://ktotyjestes.eu/grupa-wsparcia/", "availability": "https://schema.org/InStock"}}])

# ---------------------------------------------------------------- PORADNIK

poradnik = f"""<section class="hero"><div class="wrap narrow">
{crumbs("Darmowy poradnik")}
<p class="kicker">Darmowy poradnik PDF · 12 stron</p>
<h1>Pierwsze 30 dni <em>bez alkoholu</em></h1>
<p class="lead">Co dzieje się w głowie i w ciele, gdy przestajesz pić. Jak przejść przez głód alkoholowy krok po kroku. Co zrobić, gdy się potkniesz. W środku <strong>dzienniczek głodu</strong> do wydrukowania, który pokazuje, co naprawdę uruchamia chęć picia.</p>
</div></section>
<section class="alt"><div class="wrap narrow">
<div style="display:flex;gap:2rem;flex-wrap:wrap;align-items:flex-start">
<div class="okladka-link"><picture><source srcset="/grafiki/poradnik-ksiazka.webp" type="image/webp"><img class="okladka okladka-3d" src="/grafiki/poradnik-ksiazka.png" alt="Poradnik Pierwsze 30 dni bez alkoholu – Marek Środziński" width="720" height="940"></picture></div>
<div style="flex:1;min-width:260px">
<h2 style="margin-top:0">Co znajdziesz w środku</h2>
<ul><li>bezpieczeństwo: kiedy nie odstawiać alkoholu samemu i jakie objawy wymagają pomocy lekarza,</li><li>co dzieje się w dniach 1–3, 4–7 i w kolejnych tygodniach, także ze snem,</li><li>czym jest głód alkoholowy i dlaczego mija,</li><li>plan na chwilę głodu w 7 krokach,</li><li>co robić po potknięciu,</li><li>dzienniczek głodu i podsumowanie tygodnia,</li><li>odcinki podcastu z kodami QR.</li></ul>
</div></div>
<h2 id="zapis">Pobierz poradnik</h2>
{zapis_form()}
</div></section>
{CTA}"""
page("/poradnik/", "Darmowy poradnik: Pierwsze 30 dni bez alkoholu",
     "Darmowy poradnik PDF: co się dzieje po odstawieniu alkoholu, jak przejść przez głód alkoholowy i dzienniczek głodu do wydrukowania.",
     poradnik, [breadcrumb_schema("/poradnik/", "Darmowy poradnik")], image=DOMAIN + "/grafiki/poradnik-okladka.jpg")

dzieki = f"""<section class="hero"><div class="wrap narrow">
<p class="kicker">Zapis potwierdzony</p>
<h1>Dziękuję! <em>Oto Twój poradnik</em></h1>
<p class="lead">Kliknij przycisk, żeby pobrać „Pierwsze 30 dni bez alkoholu”. Zapisz plik w telefonie albo na komputerze, a strony z dzienniczkiem wydrukuj.</p>
<div class="btns"><a class="btn" href="/pliki/Pierwsze-30-dni-bez-alkoholu.pdf" download>Pobierz poradnik (PDF)</a></div>
<p>Jeśli chcesz porozmawiać o tym, co wyjdzie w Twoim dzienniczku, umów się na bezpłatną, 15-minutową rozmowę.</p>
<div class="btns">{book("Umów bezpłatną rozmowę (15 min)")}</div>
</div></section>"""
page("/poradnik/dziekuje/", "Dziękuję – pobierz poradnik", "Pobierz poradnik Pierwsze 30 dni bez alkoholu.", dzieki, noindex=True)

# ---------------------------------------------------------------- O MNIE
omnie = f"""<section class="hero about-bg" style="--about-bg:#0b0b0b"><div class="wrap">
<div class="narrow">
{crumbs("O mnie")}
<h1>Marek <em>Środziński</em></h1>
<p class="lead">Byłem uzależniony od alkoholu. Od stycznia 2020 roku jestem trzeźwy. Przeszedłem też odstawienie benzodiazepin. Dziś pomagam innym przejść tę drogę.</p>
</div>
</div></section>
<section class="alt"><div class="wrap narrow article">
<h2>Moja historia</h2>
<p>Byłem uzależniony od alkoholu. Od stycznia 2020 roku nie piję. Przeszedłem też odstawienie benzodiazepin – leków uspokajających, które miały pomagać, a zamieniły się w kolejny nałóg. Wiem, ile kosztuje każdy z tych kroków.</p>
<p>Z tego doświadczenia narodził się podcast KTO TY JESTEŚ? – ponad 160 odcinków o uzależnieniach, trzeźwieniu, DDA i depresji, czyli o tym, jak żyć, żeby nie zwariować. Po odcinkach coraz częściej piszą do mnie ludzie, którzy szukają pomocy dla siebie albo dla bliskich.</p>
<p>Dziś łączę własną drogę z wiedzą i pomagam przejść ją innym – bez oceniania i bez lukru.</p>
<h2>Kompetencje</h2>
<ul>
<li>Certyfikat ukończenia szkolenia terapeuty środowiskowego.</li>
<li>Szkolenia z pracy z osobami uzależnionymi od alkoholu oraz z DDA (Psychodia).</li>
<li>Licencjat z psychologii.</li>
<li>W trakcie studiów magisterskich z psychologii klinicznej.</li>
<li>Twórca podcastu KTO TY JESTEŚ? – ponad 160 odcinków i ponad 500 tys. wyświetleń.</li>
</ul>
<h2>Moje zasady</h2>
<p>Nie jestem lekarzem ani psychoterapeutą. Oferuję wsparcie i psychoedukację. Gdy ktoś potrzebuje leków, detoksu albo pomocy w kryzysie, kieruję do lekarza – współpracuję z psychiatrą. Swoją pracę konsultuję z superwizorem.</p>
<p>Jestem chrześcijaninem. Wiara jest dla mnie ważna, ale nikomu jej nie narzucam – pracuję z osobami wierzącymi i niewierzącymi.</p>
<p><a class="btn btn-ghost" href="/jak-pracuje/#pytania">Jak wyglądają spotkania – częste pytania</a></p>
</div></section>
{CTA}"""
page("/o-mnie/", "Marek Środziński – trzeźwy od 2020 | KTO TY JESTEŚ?",
     "Byłem uzależniony od alkoholu, trzeźwy od 2020 r., przeszedłem odstawienie benzodiazepin. Terapeuta środowiskowy, twórca podcastu KTO TY JESTEŚ?.",
     omnie, [breadcrumb_schema("/o-mnie/", "O mnie")], active="/o-mnie/")

# ---------------------------------------------------------------- JAK PRACUJĘ
jp_faq = [("Ile trwa spotkanie?", "50 minut."),
          ("Czy pierwsza rozmowa jest płatna?", "Nie. Pierwsza, 15-minutowa rozmowa telefoniczna jest bezpłatna i do niczego nie zobowiązuje."),
          ("Jak płacę za spotkania?", "Przelewem, BLIK-iem albo gotówką na miejscu."),
          ("Co, jeśli muszę odwołać spotkanie?", "Spotkanie możesz odwołać bez opłaty najpóźniej 24 godziny wcześniej. Jeśli odwołasz je później bez ważnej przyczyny zdrowotnej lub losowej, płacisz pełną cenę. W trakcie serii spotkań możesz odwołać wizytę dwa razy – przy trzecim odwołaniu kończymy współpracę."),
          ("Gdzie odbywają się spotkania stacjonarne?", "W gabinecie w centrum Szczecina. Dokładny adres dostajesz w potwierdzeniu zapisu."),
          ("Czy wszystko, co powiem, zostaje między nami?", "Tak. Obowiązuje mnie tajemnica – również jako terapeutę środowiskowego. Wyjątkiem jest bezpośrednie zagrożenie życia – wtedy wzywam pomoc."),
          ("Czy spotkania mogą być online?", "Tak. Spotykamy się przez Google Meet (link otwierasz w przeglądarce, bez instalowania) albo wideo na WhatsAppie."),
          ("Czy pomagasz osobom spoza Szczecina?", "Tak. Online spotykamy się z każdego miejsca w Polsce."),
          ("Czy muszę być trzeźwy na spotkaniu?", "Tak. Na spotkanie przychodzisz trzeźwy. Jeśli ktoś przyjdzie pod wpływem alkoholu lub innych substancji, przekładamy spotkanie na inny termin. Leki przyjmowane zgodnie z zaleceniem lekarza nie są przeszkodą."),
          ("Czy mogę przyjść z bliską osobą?", "Tak, jeśli oboje tego chcecie. Najlepiej ustalmy to wcześniej, na przykład podczas bezpłatnej rozmowy.")]
jp = f"""<section class="hero"><div class="wrap narrow">
{crumbs("Jak pracuję")}
<h1>Jak pracuję <em>i jak się zapisać</em></h1>
<p class="lead">Zaczynamy od bezpłatnej, 15-minutowej rozmowy telefonicznej. Potem spotkania indywidualne stacjonarnie w centrum Szczecina albo online.</p>
</div></section>
<section class="alt"><div class="wrap">
<h2>Jak zacząć</h2>
<div class="prices">
<div class="price"><h3>Bezpłatna rozmowa</h3><p class="amount">0 zł · 15 min</p><p>Rozmowa telefoniczna. Opowiadasz w skrócie, co się dzieje, a ja mówię, jak mogę pomóc albo dokąd się zgłosić.</p></div>
<div class="price"><h3>Spotkania indywidualne</h3><p class="amount">50 min</p><p>Stacjonarnie w centrum Szczecina albo online. Cennik pojawi się tu wkrótce – zapytaj podczas bezpłatnej rozmowy.</p></div>
<div class="price"><h3>Grupa wsparcia</h3><p class="amount">80 zł · 8 spotkań</p><p>Online, w środy o 18:00, start 3 lutego 2027. Za cały cykl z góry 544 zł. <a href="/grupa-wsparcia/">Szczegóły</a></p></div>
</div></div></section>
<section id="zapisy"><div class="wrap narrow">
<h2>Zapisy</h2>
<p class="lead">Wybierz termin bezpłatnej, 15-minutowej rozmowy. Potwierdzenie i przypomnienie przyjdą na twój e-mail.</p>
{('<div id="kalendarz" style="width:100%;min-height:620px;overflow:auto;border-radius:14px"></div><script>document.addEventListener("DOMContentLoaded",function(){if(window.Cal){Cal("inline",{elementOrSelector:"#kalendarz",calLink:"'+CAL_LINK+'",config:{layout:"month_view"}});}});</script>') if CAL_LINK else '<p><em>[Tu pojawi się kalendarz zapisów z Cal.com – wystarczy wpisać link w ustawieniach.]</em></p>'}
<p>Wolisz od razu porozmawiać?</p>
<div class="btns"><a class="btn" href="tel:{PHONE.replace(' ', '')}">Zadzwoń: {PHONE}</a><a class="btn btn-ghost" href="https://wa.me/{WHATSAPP}" rel="noopener">Napisz na WhatsAppie</a></div>
<p>Kontakt: {contact_line()}</p>
<div class="note">Spotkania to wsparcie i psychoedukacja, nie leczenie ani psychoterapia. Leczenie uzależnień jest dostępne bezpłatnie w ramach NFZ – chętnie pomogę znaleźć ośrodek.</div>
<h2 id="pytania">Najczęstsze pytania</h2>
{faq_html(jp_faq)}
</div></section>"""
page("/jak-pracuje/", "Zapisy i bezpłatna rozmowa | KTO TY JESTEŚ?",
     "Bezpłatna 15-minutowa rozmowa na start, spotkania indywidualne i grupa wsparcia. Zapisy online, stacjonarnie w Szczecinie albo online.",
     jp, [faq_schema(jp_faq), breadcrumb_schema("/jak-pracuje/", "Jak pracuję")])

# ---------------------------------------------------------------- PRYWATNOŚĆ
priv = f"""<section><div class="wrap narrow article">
{crumbs("Polityka prywatności")}
<h1>Polityka prywatności</h1>
<p>Ostatnia aktualizacja: 13 grudnia 2026 r.</p>
<h2>Kto przetwarza Twoje dane</h2>
<p>Administratorem danych jest Marek Środziński, Szczecin. Kontakt w sprawie danych: <a href="mailto:kontakt@ktotyjestes.eu">kontakt@ktotyjestes.eu</a>, tel. <a href="tel:+48456759584">+48 456 759 584</a>.</p>
<h2>Jakie dane zbieram i po co</h2>
<ul>
<li><strong>Zapis na rozmowę:</strong> imię, adres e-mail, numer telefonu i uwagi, które sam(a) wpiszesz. Służą tylko do umówienia rozmowy, potwierdzenia terminu, przypomnienia o nim i kontaktu w tej sprawie. Podstawą jest Twoja zgoda (art. 6 ust. 1 lit. a RODO) oraz podjęcie działań na Twoje żądanie przed spotkaniem (art. 6 ust. 1 lit. b RODO).</li>
<li><strong>Informacje o zdrowiu:</strong> jeśli w uwagach albo podczas rozmowy opowiesz o swoim zdrowiu, nałogu czy samopoczuciu, przetwarzam je wyłącznie na podstawie Twojej wyraźnej zgody (art. 9 ust. 2 lit. a RODO) i tylko po to, żeby dobrze przygotować się do rozmowy. Nie musisz ich podawać przy zapisie.</li>
<li><strong>Poradnik i wiadomości e-mail:</strong> adres e-mail (i imię, jeśli je podasz) – żeby wysłać Ci poradnik „Pierwsze 30 dni bez alkoholu” i, rzadko, informacje o nowych materiałach i grupie wsparcia. Podstawą jest Twoja zgoda (art. 6 ust. 1 lit. a RODO). Zapis wymaga potwierdzenia kliknięciem w link w mailu. Z listy wypiszesz się jednym kliknięciem w stopce każdej wiadomości albo mailem do mnie.</li>
<li><strong>Kontakt mailowy, telefoniczny i przez WhatsApp:</strong> dane, które sam(a) mi przekażesz, wykorzystuję tylko do odpowiedzi.</li>
<li><strong>Ochrona przed roszczeniami:</strong> podstawowe informacje o tym, kiedy i jak się kontaktowaliśmy, mogę przechowywać, żeby w razie sporu wykazać przebieg współpracy. Podstawą jest mój prawnie uzasadniony interes (art. 6 ust. 1 lit. f RODO).</li>
<li><strong>Rozliczenia:</strong> jeśli korzystasz z płatnych spotkań, dane potrzebne do rozliczeń przechowuję tak długo, jak wymagają tego przepisy.</li>
</ul>
<p>Podanie danych jest dobrowolne, ale bez imienia, e-maila i telefonu nie da się umówić rozmowy.</p>
<h2>Komu powierzam dane</h2>
<p>Nie sprzedaję ani nie udostępniam Twoich danych w celach marketingowych. Korzystam z usług firm, które przechowują dane w moim imieniu:</p>
<ul>
<li><strong>Cal.com</strong> – system zapisów (dane mogą być przetwarzane w USA – na podstawie decyzji Komisji Europejskiej o odpowiednim stopniu ochrony danych (EU-US Data Privacy Framework) lub standardowych klauzul umownych),</li>
<li><strong>Google</strong> – kalendarz i poczta, w których zapisują się terminy rozmów (na tych samych zasadach przekazywania danych do USA),</li>
<li><strong>Brevo</strong> (Sendinblue SAS, Francja) – lista adresów e-mail i wysyłka maili z poradnikiem (dane w Unii Europejskiej),</li>
<li><strong>OVH</strong> – serwer strony i skrzynka kontakt@ktotyjestes.eu (dane w Unii Europejskiej),</li>
<li><strong>WhatsApp (Meta)</strong> – tylko jeśli sam(a) napiszesz do mnie przez WhatsApp.</li>
</ul>
<h2>Jak długo przechowuję dane</h2>
<p>Adres e-mail z zapisu na poradnik przechowuję do czasu, gdy się wypiszesz albo wycofasz zgodę. Informację o tym, kiedy i jak potwierdziłeś zapis, mogę przechowywać dłużej, żeby w razie potrzeby wykazać, że zgoda została udzielona.</p>
<p>Dane z zapisu na rozmowę przechowuję do 12 miesięcy od ostatniego kontaktu, a potem je usuwam – chyba że dłuższe przechowywanie wymagają przepisy (np. rozliczenia) albo poprosisz o usunięcie wcześniej.</p>
<h2>Twoje prawa</h2>
<p>Masz prawo dostępu do swoich danych, ich poprawienia, usunięcia, ograniczenia przetwarzania i przeniesienia, a także prawo sprzeciwu wobec przetwarzania opartego na moim prawnie uzasadnionym interesie. Zgodę możesz wycofać w każdej chwili – wystarczy mail na <a href="mailto:kontakt@ktotyjestes.eu">kontakt@ktotyjestes.eu</a>. Wycofanie zgody nie wpływa na to, co działo się przed nim. Masz też prawo złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych (uodo.gov.pl).</p>
<p>Nie podejmuję wobec Ciebie decyzji w sposób zautomatyzowany i nie profiluję Cię. Nie wyznaczyłem inspektora ochrony danych – we wszystkich sprawach pisz bezpośrednio do mnie.</p>
<h2>Social media</h2>
<p>Prowadzę profile na YouTube, Facebooku, Instagramie i TikToku. Jeśli tam do mnie piszesz lub komentujesz, Twoje dane przetwarzają też te serwisy według własnych zasad. Ja wykorzystuję je tylko do odpowiedzi.</p>
<h2>Poufność</h2>
<p>To, co mówisz podczas rozmów, zostaje między nami. Wyjątkiem jest bezpośrednie zagrożenie życia – wtedy wzywam pomoc.</p>
<h2>Strona i pliki cookie</h2>
<p>Strona nie używa plików cookie do śledzenia ani reklam. Czcionki są ładowane z tego serwera, bez Google Fonts. Przy wyświetlaniu miniatur odcinków Twoja przeglądarka łączy się z serwerami YouTube (Google). Kalendarz zapisów pochodzi z Cal.com, który może używać niezbędnych plików cookie, żeby rezerwacja działała.</p>
<p>Strona ma własny, prosty licznik odwiedzin. Zapisuje wyłącznie zbiorcze liczby: którą podstronę otwarto i skąd nastąpiło wejście (na przykład z wyszukiwarki, YouTube albo Facebooka). Nie zapisuje adresu IP, nie używa plików cookie i nie tworzy identyfikatorów, więc nie da się z tych danych rozpoznać żadnej osoby. Dane są przechowywane na serwerze strony i nie są przekazywane nikomu.</p>
<p><small>© 2026 Marek Środziński. Treść tej polityki prywatności jest chroniona prawem autorskim. Kopiowanie jej w całości lub w części bez mojej zgody jest zabronione.</small></p>
</div></section>"""
page("/polityka-prywatnosci/", "Polityka prywatności | KTO TY JESTEŚ?", "Polityka prywatności strony ktotyjestes.eu.", priv)

page("/404", "Nie znaleziono strony | KTO TY JESTEŚ?", "Nie ma takiej strony.", noindex=True, body=
     f"""<section class="hero"><div class="wrap narrow"><h1>Tej strony <em>nie ma</em></h1>
<p class="lead">Może szukasz jednego z tematów:</p><ul>{"".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)}</ul>
<div class="btns"><a class="btn" href="/">Strona główna</a></div></div></section>""")

# ---------------------------------------------------------------- BLOG
BLOG = json.load(open(os.path.join(os.path.dirname(__file__), "blog_posts.json"), encoding="utf-8"))
BLOG.sort(key=lambda x: x["date"], reverse=True)

def pl_date(iso):
    y, m, d = iso[:10].split("-")
    return f"{int(d)} {MONTHS[int(m)-1]} {y}"

def video_embed(vid):
    title = VIDEOS.get(vid, ("Obejrzyj odcinek na YouTube", ""))[0]
    return (f'<a class="ep" href="https://www.youtube.com/watch?v={vid}" rel="noopener" style="max-width:520px;margin:1.5rem 0">'
            f'<div class="thumb"><img src="{yt_thumb(vid)}" alt="" loading="lazy" width="320" height="180">'
            f'<span class="play" aria-hidden="true">▶</span></div><div class="body"><h3>{html.escape(title)}</h3><time>Obejrzyj na YouTube</time></div></a>')

for post in BLOG:
    body_html = re.sub(r"<p>\[\[VIDEO:([\w-]+)\]\]</p>", lambda m: video_embed(m.group(1)), post["html"])
    path = f"/{post['slug']}/"
    short = post["title"] if len(post["title"]) <= 60 else post.get("seo_title", post["title"][:57].rsplit(" ", 1)[0] + "…")
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": post["title"][:110],
           "description": post["desc"], "datePublished": post["date"], "dateModified": post["modified"],
           "author": {"@id": DOMAIN + "/#marek"}, "publisher": {"@id": DOMAIN + "/#marek"},
           "mainEntityOfPage": DOMAIN + path, "inLanguage": "pl-PL", "image": DOMAIN + "/assets/img/og.jpg"}
    vm = re.search(r"\[\[VIDEO:([\w-]+)\]\]", post["html"])
    og_img = f"https://i.ytimg.com/vi/{vm.group(1)}/maxresdefault.jpg" if vm else None
    if og_img: art["image"] = og_img
    page(path, f"{short}", post["desc"], f"""<section><div class="wrap narrow article">
<p class="crumbs"><a href="/">Strona główna</a> › <a href="/blog/">Blog</a></p>
<h1 style="font-size:clamp(2rem,5vw,3.4rem)">{html.escape(post["title"])}</h1>
<p class="kicker">Marek Środziński · <time datetime="{post["date"]}">{pl_date(post["date"])}</time></p>
{body_html}
</div></section>
{CTA}""", [art, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Strona główna", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": DOMAIN + "/blog/"},
        {"@type": "ListItem", "position": 3, "name": post["title"], "item": DOMAIN + path}]}], image=og_img)

page("/blog/", "Blog o uzależnieniach i trzeźwieniu | KTO TY JESTEŚ?",
     "Artykuły o alkoholu, benzodiazepinach, uzależnieniach i zdrowiu psychicznym. Marek Środziński, podcast KTO TY JESTEŚ?.",
     f"""<section class="hero"><div class="wrap narrow">{crumbs("Blog")}
<h1>Blog</h1><p class="lead">Artykuły o uzależnieniach, trzeźwieniu i zdrowiu psychicznym.</p></div></section>
<section class="alt"><div class="wrap"><div class="grid">
{"".join(f'<a class="card" href="/{p["slug"]}/"><p class="kicker" style="margin-bottom:.6rem">{pl_date(p["date"])}</p><h3>{html.escape(p["title"])}</h3><p>{html.escape(p["desc"])}</p><span class="more">Czytaj →</span></a>' for p in BLOG)}
</div></div></section>{CTA}""", [breadcrumb_schema("/blog/", "Blog")])

# ---------------------------------------------------------------- ODCINKI (strona każdego odcinka + mapa wideo)
ODCINKI_PUBLICZNE = True  # Marek 17.12: publikować, ale bez linków w menu i na stronie głównej
import unicodedata
ODC = json.load(open(os.path.join(os.path.dirname(__file__), "podcast_odcinki.json"), encoding="utf-8"))
ODC.sort(key=lambda x: x["data"], reverse=True)

def slugify(t):
    t = t.replace("ł", "l").replace("Ł", "L")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:70].rstrip("-") or "odcinek"

def odc_tytul(t):
    return re.sub(r"\s*[-–|]\s*(Alkoholizm\s*[-–]\s*)?KTO TY JESTEŚ\??\s*$", "", t).strip()

RYZYKO = re.compile(r"\d\s?(mg|mcg|µg|ml|tabl)|dawk|witamin|magnez|suplement|ashwagand|melatonin|\bcbd\b|taper", re.I)
def bez_dawek(t):
    """Usuwa zdania z dawkami i suplementami (zasada: bez dawek i schematów na stronie)."""
    out = []
    for line in t.split("\n"):
        zd = re.split(r"(?<=[.!?…])\s+", line)
        out.append(" ".join(z for z in zd if not RYZYKO.search(z)))
    return "\n".join(out)

def odc_opis(o):
    out = []
    for l in o.split("\n"):
        if re.search(r"patronite|buycoffee|wesprzyj|postaw mi kaw|zasubskrybuj|bit\.ly/ktotyjestes|spoti\.fi|anchor\.fm|={3,}|_{3,}|ZNAJDZIESZ MNIE", l, re.I):
            continue
        out.append(l)
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    t = bez_dawek(t)
    paras = []
    for p in t.split("\n\n"):
        p = html.escape(p.strip())
        p = re.sub(r"(https?://[^\s<]+)", r'<a href="\1" rel="noopener nofollow">\1</a>', p)
        if p: paras.append("<p>" + p.replace("\n", "<br>") + "</p>")
    return "\n".join(paras)

def iso_dur(s):
    s = int(s or 0); return f"PT{s//3600}H{s%3600//60}M{s%60}S"

uzyte = set(); ODC_PATHS = []
for o in ODC:
    tyt = odc_tytul(o["tytul"]); sl = slugify(tyt)
    while sl in uzyte: sl += "-2"
    uzyte.add(sl); o["_path"] = f"/odcinki/{sl}/"; o["_tyt"] = tyt
for i, o in enumerate(ODC):
    path = o["_path"]; tyt = o["_tyt"]
    czyste = [l for l in o.get("opis", "").split("\n") if not re.search(r"patronite|buycoffee|wesprzyj|kaw|zasubskrybuj|bezpłatna, 15|={3,}|_{3,}|ZNAJDZIESZ", l, re.I)]
    opis_txt = re.sub(r"\s+", " ", re.sub(r"https?://\S+|[#@]\S+", "", bez_dawek("\n".join(czyste)))).strip()
    desc = (opis_txt[:150].rsplit(" ", 1)[0] + "…") if len(opis_txt) > 155 else (opis_txt or tyt)
    thumb = f"https://i.ytimg.com/vi/{o['id']}/hqdefault.jpg"
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": tyt[:100], "description": desc or tyt,
             "thumbnailUrl": thumb, "uploadDate": o["data"], "duration": iso_dur(o.get("sekundy")),
             "embedUrl": f"https://www.youtube-nocookie.com/embed/{o['id']}", "contentUrl": f"https://www.youtube.com/watch?v={o['id']}",
             "inLanguage": "pl-PL", "author": {"@id": DOMAIN + "/#marek"}}
    sasiedzi = [x for x in (ODC[i-1] if i > 0 else None, ODC[i+1] if i + 1 < len(ODC) else None) if x]
    dalej = "".join(f'<li><a href="{x["_path"]}">{html.escape(x["_tyt"])}</a></li>' for x in sasiedzi)
    mins = round(int(o.get("sekundy") or 0) / 60)
    page(path, f"{tyt[:52]} | Podcast KTO TY JESTEŚ?", desc, f"""<section><div class="wrap narrow article">
<p class="crumbs"><a href="/">Strona główna</a> › <a href="/odcinki/">Odcinki</a></p>
<h1 style="font-size:clamp(1.8rem,4.5vw,3rem)">{html.escape(tyt)}</h1>
<p class="kicker">Marek Środziński · <time datetime="{o["data"][:10]}">{pl_date(o["data"])}</time>{f" · {mins} min" if mins else ""}</p>
<div style="position:relative;padding-top:56.25%;border-radius:14px;overflow:hidden;margin:1.5rem 0;background:#000">
<iframe src="https://www.youtube-nocookie.com/embed/{o['id']}" title="{html.escape(tyt)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>
<p><a href="https://www.youtube.com/watch?v={o['id']}" rel="noopener">Obejrzyj na YouTube</a> · <a href="{SOCIAL["Spotify"]}" rel="noopener">Posłuchaj na Spotify</a></p>
<h2>O odcinku</h2>
{odc_opis(o.get("opis", ""))}
<div class="note">Materiał ma charakter psychoedukacyjny i nie zastępuje lekarza. W zagrożeniu życia dzwoń pod 112. Telefon zaufania dla dorosłych: 116 123.</div>
{f'<h2>Inne odcinki</h2><ul>{dalej}</ul>' if dalej else ''}
</div></section>
{CTA}""", [video, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Strona główna", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Odcinki", "item": DOMAIN + "/odcinki/"},
        {"@type": "ListItem", "position": 3, "name": tyt, "item": DOMAIN + path}]}], image=f"https://i.ytimg.com/vi/{o['id']}/maxresdefault.jpg", noindex=not ODCINKI_PUBLICZNE)
    ODC_PATHS.append(path)

page("/odcinki/", "Wszystkie odcinki podcastu KTO TY JESTEŚ?",
     f"{len(ODC)} odcinków o uzależnieniu od alkoholu i leków, trzeźwieniu, depresji i DDA. Marek Środziński, podcast KTO TY JESTEŚ?.",
     f"""<section class="hero"><div class="wrap narrow">{crumbs("Odcinki")}
<h1>Odcinki podcastu</h1><p class="lead">{len(ODC)} rozmów o uzależnieniach, trzeźwieniu i odnajdywaniu siebie. Obejrzyj na stronie, na YouTube albo posłuchaj na Spotify.</p></div></section>
<section class="alt"><div class="wrap"><div class="eps">
{"".join(f'<a class="ep" href="{o["_path"]}"><div class="thumb"><img src="{yt_thumb(o["id"])}" alt="" loading="lazy" width="320" height="180"><span class="play" aria-hidden="true">▶</span></div><div class="body"><h3>{html.escape(o["_tyt"])}</h3><time datetime="{o["data"][:10]}">{pl_date(o["data"])}</time></div></a>' for o in ODC)}
</div></div></section>{CTA}""", [breadcrumb_schema("/odcinki/", "Odcinki")], noindex=not ODCINKI_PUBLICZNE)

with open(os.path.join(OUT, "sitemap-wideo.xml" if ODCINKI_PUBLICZNE else "sitemap-wideo-szkic.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n')
    for o in ODC:
        e = lambda s: html.escape(s, quote=True)
        czyste = [l for l in o.get("opis", "").split("\n") if not re.search(r"patronite|buycoffee|wesprzyj|kaw|zasubskrybuj|bezpłatna, 15|={3,}|_{3,}|ZNAJDZIESZ", l, re.I)]
        opis_txt = re.sub(r"\s+", " ", re.sub(r"https?://\S+", "", bez_dawek("\n".join(czyste)))).strip()[:900] or o["_tyt"]
        f.write(f'  <url><loc>{DOMAIN}{o["_path"]}</loc><video:video>'
                f'<video:thumbnail_loc>https://i.ytimg.com/vi/{o["id"]}/hqdefault.jpg</video:thumbnail_loc>'
                f'<video:title>{e(o["_tyt"][:100])}</video:title><video:description>{e(opis_txt)}</video:description>'
                f'<video:player_loc>https://www.youtube-nocookie.com/embed/{o["id"]}</video:player_loc>'
                f'<video:duration>{int(o.get("sekundy") or 0)}</video:duration>'
                f'<video:publication_date>{o["data"]}</video:publication_date>'
                f'<video:family_friendly>yes</video:family_friendly></video:video></url>\n')
    f.write("</urlset>\n")


# ---------------------------------------------------------------- LICZNIK TRZEŹWOŚCI (noindex do akceptacji Marka)
LICZNIK_PUBLICZNY = True
_pole = "width:100%;font-size:1.1rem;padding:.7rem;border-radius:10px;border:2px solid #3a3a3a;background:#151515;color:#f4f1ea"
licznik_body = f"""<section class="hero"><div class="wrap narrow">{crumbs("Licznik trzeźwości")}
<h1>Licznik trzeźwości</h1>
<p class="lead">Policz, ile dni jesteś wolny od nałogu i ile pieniędzy już zostało w Twojej kieszeni. Alkohol, papierosy, leki, hazard, cokolwiek.</p></div></section>
<section class="alt"><div class="wrap narrow">
<form id="lk" onsubmit="return false">
<p><label for="lk-co"><strong>Od czego jesteś wolny?</strong></label><br>
<input id="lk-co" list="lk-lista" maxlength="40" placeholder="np. alkohol" style="{_pole}">
<datalist id="lk-lista"><option value="alkohol"><option value="papierosy"><option value="e-papierosy"><option value="leki uspokajające"><option value="marihuana"><option value="hazard"><option value="napoje energetyczne"></datalist></p>
<p><label for="lk-od"><strong>Od kiedy?</strong></label><br><input id="lk-od" type="date" required style="{_pole};max-width:260px"></p>
<p><label for="lk-kwota"><strong>Ile na to wydawałeś?</strong> (zł, nieobowiązkowo)</label><br>
<span style="display:flex;gap:.6rem;flex-wrap:wrap"><input id="lk-kwota" type="number" min="0" step="1" inputmode="decimal" placeholder="np. 30" style="{_pole};max-width:160px">
<select id="lk-okres" style="{_pole};max-width:200px"><option value="1">złotych dziennie</option><option value="7">złotych tygodniowo</option><option value="30.44">złotych miesięcznie</option></select></span></p>
<p><label for="lk-czas"><strong>Ile czasu dziennie Ci to zabierało?</strong> (godziny, nieobowiązkowo)</label><br><input id="lk-czas" type="number" min="0" max="24" step="0.5" inputmode="decimal" placeholder="np. 2" style="{_pole};max-width:160px"></p>
</form>
<div id="lk-wynik" role="status" aria-live="polite" style="margin-top:2rem"></div>
<div id="lk-akcje" class="btns" hidden><button class="btn" type="button" id="lk-grafika">Pobierz grafikę do udostępnienia</button><button class="btn btn-ghost" type="button" id="lk-udostepnij">Udostępnij</button></div>
<canvas id="lk-canvas" width="1080" height="1080" hidden></canvas>
<p class="small">Twoje dane zostają tylko w Twojej przeglądarce. Nic nie wysyłam na serwer.</p>
<div class="note">Potknięcie nie przekreśla drogi. Jeśli wróciłeś do nałogu, ustaw nową datę i licz dalej. Gdy jest bardzo źle: 112, telefon zaufania dla dorosłych 116 123. Przy odstawianiu alkoholu po długim piciu albo leków uspokajających skonsultuj się z lekarzem.</div>
</div></section>
<script>
(function(){{
var $=function(i){{return document.getElementById(i)}}, f=["co","od","kwota","okres","czas"];
function zapisz(){{try{{var d={{}};f.forEach(function(k){{d[k]=$("lk-"+k).value}});localStorage.setItem("licznik",JSON.stringify(d))}}catch(e){{}}}}
function wczytaj(){{try{{var d=JSON.parse(localStorage.getItem("licznik")||"{{}}");f.forEach(function(k){{if(d[k])$("lk-"+k).value=d[k]}})}}catch(e){{}}}}
function zl(x){{return Math.round(x).toLocaleString("pl-PL")+" zł"}}
function dni(n){{return n===1?"1 dzień":n+" dni"}}
var KAMIENIE=[[1,"Pierwsza doba za Tobą."],[7,"Tydzień. Najtrudniejsze pierwsze dni są już za Tobą."],[30,"Miesiąc. To już nowy nawyk, nie przypadek."],[90,"90 dni. Mózg ma czas, żeby się przestawiać."],[180,"Pół roku."],[365,"Rok. Pełny cykl świąt, urodzin i trudnych dni."],[730,"Dwa lata."],[1825,"Pięć lat."]];
var stan=null;
function licz(){{
  var od=$("lk-od").value, w=$("lk-wynik");
  if(!od){{w.innerHTML="";$("lk-akcje").hidden=true;return}}
  var start=new Date(od+"T00:00:00"), teraz=new Date(), ms=teraz-start;
  if(isNaN(ms)||ms<0){{w.innerHTML="<p>Wybierz datę z przeszłości albo dzisiejszą.</p>";$("lk-akcje").hidden=true;return}}
  var d=Math.floor(ms/864e5), h=Math.floor(ms/36e5);
  var kw=parseFloat(($("lk-kwota").value||"0").replace(",",".")), okr=parseFloat($("lk-okres").value), oszcz=kw>0?kw/okr*ms/864e5:0;
  var cz=parseFloat(($("lk-czas").value||"0").replace(",",".")), godz=cz>0?cz*ms/864e5:0;
  var co=($("lk-co").value||"nałogu").trim();
  var nast=KAMIENIE.filter(function(k){{return k[0]>d}})[0], ost=KAMIENIE.filter(function(k){{return k[0]<=d}}).pop();
  var html='<p class="kicker">Bez: '+co.replace(/[<>&]/g,"")+'</p><p style="font-size:clamp(2.6rem,9vw,4.6rem);font-weight:800;line-height:1;margin:.2rem 0">'+dni(d)+'</p><p class="lead">czyli '+h.toLocaleString("pl-PL")+' godzin</p><ul>';
  if(oszcz>0)html+='<li><strong>'+zl(oszcz)+'</strong> zostało w Twojej kieszeni. Rocznie to '+zl(kw/okr*365)+'.</li>';
  if(godz>0)html+='<li><strong>'+Math.round(godz).toLocaleString("pl-PL")+' godzin</strong> odzyskanego czasu.</li>';
  if(ost)html+='<li>'+ost[1]+'</li>';
  if(nast)html+='<li>Następny próg: '+dni(nast[0])+', za '+dni(nast[0]-d)+'.</li>';
  html+='</ul><p>Gratuluję. Każdy z tych dni to Twoja decyzja.</p><p><a class="btn" href="/jak-pracuje/#zapisy">Chcesz pogadać? Bezpłatna rozmowa (15 min)</a></p>';
  w.innerHTML=html; $("lk-akcje").hidden=false; stan={{d:d,co:co,oszcz:oszcz}}; zapisz();
}}
function grafika(){{
  var c=$("lk-canvas"),x=c.getContext("2d");
  x.fillStyle="#0b0b0b";x.fillRect(0,0,1080,1080);
  x.fillStyle="#f5c542";x.fillRect(0,0,1080,16);x.fillRect(0,1064,1080,16);
  x.textAlign="center";x.fillStyle="#f4f1ea";
  x.font="700 54px system-ui,sans-serif";x.fillText("Jestem wolny od: "+stan.co.slice(0,24),540,300);
  x.fillStyle="#f5c542";x.font="800 260px system-ui,sans-serif";x.fillText(String(stan.d),540,600);
  x.fillStyle="#f4f1ea";x.font="700 80px system-ui,sans-serif";x.fillText(stan.d===1?"dzień":"dni",540,700);
  if(stan.oszcz>0){{x.font="500 50px system-ui,sans-serif";x.fillText(zl(stan.oszcz)+" zostało w kieszeni",540,800)}}
  x.fillStyle="#bdb8ad";x.font="500 40px system-ui,sans-serif";x.fillText("Policz swoje dni: ktotyjestes.eu/licznik-trzezwosci",540,980);
  return c;
}}
$("lk-grafika").onclick=function(){{var a=document.createElement("a");a.download="licznik-trzezwosci.png";a.href=grafika().toDataURL("image/png");a.click()}};
$("lk-udostepnij").onclick=function(){{
  var url=location.origin+"/licznik-trzezwosci/", t="Jestem wolny od "+stan.co+" od "+dni(stan.d)+". Policz swoje dni:";
  grafika().toBlob(function(b){{
    try{{var file=new File([b],"licznik-trzezwosci.png",{{type:"image/png"}});
      if(navigator.canShare&&navigator.canShare({{files:[file]}})){{navigator.share({{files:[file],text:t+" "+url}});return}}}}catch(e){{}}
    if(navigator.share){{navigator.share({{title:"Licznik trzeźwości",text:t,url:url}}).catch(function(){{}})}}
    else{{window.open("https://www.facebook.com/sharer/sharer.php?u="+encodeURIComponent(url),"_blank","noopener")}}
  }});
}};
wczytaj(); f.forEach(function(k){{$("lk-"+k).addEventListener("input",licz)}}); licz(); setInterval(licz,60000);
}})();
</script>
{CTA}"""
page("/licznik-trzezwosci/", "Licznik trzeźwości – ile dni i ile zaoszczędziłeś | KTO TY JESTEŚ?",
     "Policz dni bez alkoholu, papierosów, leków czy hazardu i ile pieniędzy zostało w kieszeni. Grafika do udostępnienia. Za darmo, bez logowania.",
     licznik_body, [breadcrumb_schema("/licznik-trzezwosci/", "Licznik trzeźwości")], noindex=not LICZNIK_PUBLICZNY, image=DOMAIN + "/grafiki/licznik-trzezwosci.jpg")


# ---------------------------------------------------------------- TEST „Czy moje picie to już problem?” (autorski, Marek Środziński)
TEST_PUBLICZNY = True  # Marek zaakceptował 18.12
TEST_PYT = [
    "Czy zdarza Ci się wypić więcej albo pić dłużej, niż planowałeś?",
    "Czy próbowałeś ograniczyć picie albo zrobić przerwę i nie wyszło?",
    "Czy myślisz o alkoholu, kiedy nie pijesz – liczysz godziny do wieczoru, wypatrujesz okazji?",
    "Czy dziś potrzebujesz więcej alkoholu niż kiedyś, żeby poczuć to samo?",
    "Czy po piciu masz drżenie rąk, poty, niepokój albo bezsenność, które mijają po kolejnym drinku?",
    "Czy pijesz, żeby uspokoić nerwy, zasnąć albo nie myśleć o problemach?",
    "Czy przez picie zawaliłeś coś w pracy, w domu albo wobec bliskich?",
    "Czy ktoś bliski martwi się Twoim piciem albo prosił, żebyś pił mniej?",
    "Czy ukrywasz, ile pijesz, albo pijesz po kryjomu?",
    "Czy rezygnujesz z dawnych pasji i spotkań, bo wolisz pić albo odchorowujesz picie?",
    "Czy po piciu zdarzają Ci się luki w pamięci?",
    "Czy pijesz dalej, choć widzisz, że szkodzi to Twojemu zdrowiu albo relacjom?",
]
_op = lambda n: "".join(f'<label style="display:inline-flex;gap:.4rem;align-items:center;margin:.3rem 1rem .3rem 0;font-size:1.1rem"><input type="radio" name="q{n}" value="{v}" style="width:1.3rem;height:1.3rem"> {l}</label>' for v, l in ((0, "Nigdy"), (1, "Czasem"), (2, "Często")))
test_pyt_html = "".join(f'<fieldset style="border:0;border-top:1px solid #2a2a2a;padding:1rem 0;margin:0"><legend style="font-weight:700;font-size:1.15rem;padding:0;margin-bottom:.4rem">{i+1}. {html.escape(q)}</legend>{_op(i)}</fieldset>' for i, q in enumerate(TEST_PYT))
test_body = f"""<section class="hero"><div class="wrap narrow">{crumbs("Czy moje picie to już problem?")}
<h1>Czy moje picie to już problem?</h1>
<p class="lead">13 krótkich pytań. Odpowiadaj szczerze, o ostatnich 12 miesiącach. Nikt poza Tobą nie zobaczy odpowiedzi – nic nie wysyłam na serwer.</p></div></section>
<section class="alt"><div class="wrap narrow">
<form id="tp" onsubmit="return false">
{test_pyt_html}
<fieldset style="border:0;border-top:1px solid #2a2a2a;padding:1rem 0;margin:0"><legend style="font-weight:700;font-size:1.15rem;padding:0;margin-bottom:.4rem">13. Czy w ostatnim czasie miewasz myśli, że nie warto żyć albo że lepiej by było zniknąć?</legend>{_op("s")}</fieldset>
<p><button class="btn" type="button" id="tp-licz">Pokaż wynik</button></p>
</form>
<div id="tp-wynik" role="status" aria-live="polite" tabindex="-1" style="margin-top:1.5rem"></div>
<p class="small" style="margin-top:2.5rem;font-size:.85rem;opacity:.8">Test nie jest standaryzowanym narzędziem diagnostycznym. Wynik nie jest diagnozą i nie zastępuje rozmowy z lekarzem ani specjalistą. Ma pomóc Ci przyjrzeć się swojemu piciu.<br>© 2026 Marek Środziński. Wszelkie prawa zastrzeżone. Kopiowanie, rozpowszechnianie i wykorzystywanie testu w całości lub w części bez pisemnej zgody autora jest zabronione.</p>
</div></section>
<script>
(function(){{
var N={len(TEST_PYT)};
document.getElementById("tp-licz").onclick=function(){{
  var f=document.getElementById("tp"), w=document.getElementById("tp-wynik"), suma=0, brak=0;
  for(var i=0;i<N;i++){{var r=f.querySelector('input[name="q'+i+'"]:checked'); if(r) suma+=+r.value; else brak++;}}
  if(brak){{w.innerHTML="<p><strong>Odpowiedz na wszystkie pytania ("+brak+" bez odpowiedzi).</strong></p>";w.focus();return}}
  var s=f.querySelector('input[name="qs"]:checked'), kryzys=s&&+s.value>0, odstaw=+(f.querySelector('input[name="q4"]:checked').value)>0;
  var h="";
  if(kryzys) h+='<div class="crisis" style="margin-bottom:1.5rem"><h2>Nie zostawaj z tym sam</h2><p>Myśli, że nie warto żyć, to sygnał, żeby od razu porozmawiać z kimś. Zadzwoń na telefon zaufania dla dorosłych <a href="tel:116123">116 123</a> (bezpłatnie). Jeśli jesteś w niebezpieczeństwie, dzwoń pod <a href="tel:112">112</a>.</p></div>';
  var t,o;
  if(suma<=2){{t="Nie widać wyraźnych sygnałów problemu";o="Twoje odpowiedzi nie pokazują wyraźnych sygnałów problemu z alkoholem. Skoro jednak zrobiłeś ten test, może coś Cię niepokoi. Warto o tym porozmawiać.";}}
  else if(suma<=8){{t="Pojawiają się sygnały ostrzegawcze";o="Część odpowiedzi pokazuje, że alkohol zaczyna mieć wpływ na Twoje życie. To dobry moment, żeby się zatrzymać – zanim problem urośnie.";}}
  else if(suma<=15){{t="Wiele sygnałów, że alkohol przejmuje kontrolę";o="Twoje odpowiedzi pokazują wiele typowych sygnałów uzależnienia. Nie musisz radzić sobie z tym sam. Porozmawiaj z kimś, kto zna ten temat.";}}
  else {{t="Bardzo wiele sygnałów uzależnienia";o="Twoje odpowiedzi pokazują bardzo wiele sygnałów uzależnienia od alkoholu. To nie wyrok – z tego naprawdę się wychodzi. Ale warto zrobić to z pomocą, nie samemu.";}}
  h+='<p class="kicker">Twój wynik: '+suma+' z '+(2*N)+' punktów</p><h2>'+t+'</h2><p>'+o+'</p>';
  if(odstaw) h+='<div class="note"><strong>Ważne:</strong> drżenie rąk, poty i niepokój po piciu mogą oznaczać zespół abstynencyjny. Nie przerywaj nagle picia na własną rękę po długim piciu – najpierw skonsultuj się z lekarzem. Odstawienie bez opieki może być niebezpieczne.</div>';
  h+='<div class="btns" style="margin-top:1.5rem"><a class="btn" href="/jak-pracuje/#zapisy">Porozmawiajmy – bezpłatna rozmowa (15 min)</a><a class="btn btn-ghost" href="/poradnik/">Darmowy poradnik „Pierwsze 30 dni”</a></div>';
  w.innerHTML=h; w.focus(); w.scrollIntoView({{behavior:"smooth",block:"start"}});
}};
}})();
</script>
{CTA}"""
page("/czy-moje-picie-to-problem/", "Czy moje picie to już problem? Test – 13 pytań | KTO TY JESTEŚ?",
     "Krótki test: 13 pytań o Twoje picie w ostatnim roku. Wynik od razu, bez logowania i bez zapisywania odpowiedzi. Autor: Marek Środziński.",
     test_body, [breadcrumb_schema("/czy-moje-picie-to-problem/", "Czy moje picie to już problem?")], noindex=not TEST_PUBLICZNY, image=DOMAIN + "/grafiki/test-picie.jpg")


# ---------------------------------------------------------------- EBOOK „Pije i nie chce się leczyć” (noindex do akceptacji Marka)
EBOOK_PUBLICZNY = True   # Marek: „Możesz wrzucać stronę” (25.12)
EBOOK_PRZED = False      # sprzedaż od 26.12.2026 („odpalaj sprzedaż już teraz”); przedsprzedaż (zapis e-mail, bez płatności) do premiery
EBOOK_PREMIERA = "29 grudnia 2026"
EBOOK_CENA = "49"
EBOOK_LINK = "https://www.naffy.io/kto-ty-jestes/pije-i-nie-chce-sie-leczyc"

_IK = {
 "pytanie": '<circle cx="24" cy="24" r="10"/><path d="M14 46c0-6 4-10 10-10s10 4 10 10"/><path d="M40 10c0-3 2-5 5-5s5 2 5 5-3 4-5 5v3"/><circle cx="45" cy="23" r="1.6" fill="currentColor"/>',
 "roznica": '<path d="M16 8h28l10 12-24 32L6 20z"/><path d="M6 20h48M24 8l-6 12 12 32 12-32-6-12"/>',
 "zmiana": '<path d="M6 48h48"/><path d="M14 40l10-10 8 6 16-18"/><path d="M38 18h10v10"/>',
 "srodek": '<path d="M30 14c-6-4-14-5-22-4v34c8-1 16 0 22 4 6-4 14-5 22-4V10c-8-1-16 0-22 4z"/><path d="M30 14v34"/><path d="M14 20h9M14 27h9M37 20h9M37 27h9"/>',
 "autor": '<rect x="22" y="6" width="16" height="26" rx="8"/><path d="M14 26c0 9 7 16 16 16s16-7 16-16M30 42v10M22 52h16"/>',
 "kup": '<rect x="10" y="22" width="40" height="30" rx="4"/><path d="M20 22v-6a10 10 0 0 1 20 0v6"/><path d="M24 37l5 5 9-10"/>',
 "faq": '<path d="M8 10h44v30H26l-10 10V40H8z"/><path d="M26 20c0-3 2-5 4-5s4 2 4 4-4 3-4 6"/><circle cx="30" cy="31" r="1.6" fill="currentColor"/>',
 "sos": '<path d="M16 8l8 2 4 10-6 4c3 6 8 11 14 14l4-6 10 4 2 8c-2 4-6 6-10 6C24 50 10 36 10 18c0-4 2-8 6-10z"/>',
}
def ikona(n):
    return f'<div aria-hidden="true" style="width:72px;height:72px;border-radius:50%;border:2px solid #e0a800;display:flex;align-items:center;justify-content:center;margin:0 0 .8rem;background:radial-gradient(circle,rgba(224,168,0,.18),transparent 70%)"><svg viewBox="0 0 60 60" width="40" height="40" fill="none" stroke="#ffc629" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="color:#ffc629">{_IK[n]}</svg></div>'

def kup(label=None, ghost=False):
    t = label or ("Jestem zainteresowany – zamów w przedsprzedaży" if EBOOK_PRZED else f"Kupuję przewodnik – {EBOOK_CENA} zł")
    href = "#kup" if EBOOK_PRZED else (EBOOK_LINK or "#kup")
    return f'<a class="btn{" btn-ghost" if ghost else ""}" href="{href}"{" rel=noopener" if EBOOK_LINK else ""}>{html.escape(t)}</a>'

def kup_blok():
    return f'<div class="btns" style="justify-content:center">{kup("Kupuję i pobieram przewodnik")}</div>\n<p style="font-size:.95rem;opacity:.85">Płatność jednorazowa: BLIK, karta, Apple Pay, Google Pay. Plik od razu na maila.</p>'
_inp = "width:100%;max-width:420px;font-size:1.1rem;padding:.7rem;border-radius:10px;border:2px solid #3a3a3a;background:#151515;color:#f4f1ea"
def przed_form():
    return f"""<div style="text-align:left;max-width:460px;margin:1.2rem auto 0">
<h3 style="margin:0 0 .5rem">Zamów w przedsprzedaży</h3>
<p>Zostaw adres e-mail. W dniu premiery, {EBOOK_PREMIERA}, wyślę Ci link do zakupu. Teraz nic nie płacisz i do niczego się nie zobowiązujesz.</p>
<form id="przed-form" novalidate>
<p><label for="p-email"><strong>Adres e-mail</strong></label><br><input id="p-email" name="email" type="email" autocomplete="email" required style="{_inp}"></p>
<p><label for="p-imie">Imię (nieobowiązkowo)</label><br><input id="p-imie" name="imie" type="text" autocomplete="given-name" maxlength="40" style="{_inp}"></p>
<p style="position:absolute;left:-5000px" aria-hidden="true"><input name="strona" tabindex="-1" autocomplete="off"></p>
<p><label style="display:flex;gap:.6rem;align-items:flex-start"><input type="checkbox" name="zgoda" value="tak" required style="width:1.4rem;height:1.4rem;margin-top:.2rem;flex:none"> <span>Zgadzam się na wiadomość o premierze przewodnika oraz na rzadkie wiadomości od Marka Środzińskiego o nowych materiałach. Zgodę mogę wycofać w każdej chwili. Szczegóły w <a href="/polityka-prywatnosci/">polityce prywatności</a>.</span></label></p>
<p><button class="btn" type="submit">Zamawiam w przedsprzedaży</button></p>
<p id="przed-msg" role="status" aria-live="polite" style="font-weight:700"></p>
</form>
<p style="font-size:.9rem;opacity:.85">Dostaniesz maila z linkiem potwierdzającym. Nie wysyłam spamu i nie przekazuję adresów nikomu.</p></div>
<script>
document.getElementById("przed-form").addEventListener("submit", function(e){{
  e.preventDefault(); var f=this, m=document.getElementById("przed-msg"), b=f.querySelector("button");
  if(!f.email.value || f.email.value.indexOf("@")<1){{ m.textContent="Wpisz poprawny adres e-mail."; f.email.focus(); return; }}
  if(!f.zgoda.checked){{ m.textContent="Zaznacz zgodę, żebym mógł napisać do Ciebie w dniu premiery."; return; }}
  b.disabled=true; m.textContent="Wysyłam…";
  fetch("/przedsprzedaz.php",{{method:"POST",body:new FormData(f)}}).then(function(r){{return r.json();}}).then(function(d){{
    m.textContent=d.msg; if(d.ok){{ f.reset(); }} b.disabled=false;
  }}).catch(function(){{ m.textContent="Coś poszło nie tak. Spróbuj ponownie za chwilę."; b.disabled=false; }});
}});
</script>"""

EB_FAQ = ([("Jak działa przedsprzedaż?",
     "Zostawiasz adres e-mail i potwierdzasz go jednym kliknięciem. Teraz nic nie płacisz. W dniu premiery, 29 grudnia 2026, dostaniesz maila z linkiem do zakupu. Jeśli zmienisz zdanie, po prostu nie kupujesz.")] if EBOOK_PRZED else []) + [
    ("Czy mogę zmusić alkoholika do leczenia?",
     "Leczenie uzależnienia w Polsce jest co do zasady dobrowolne. Obowiązek leczenia może nałożyć tylko sąd, a drogę do sądu otwiera wniosek do gminnej komisji rozwiązywania problemów alkoholowych. W przewodniku opisuję tę procedurę krok po kroku: co napisać we wniosku, co dzieje się potem i czego się spodziewać."),
    ("Co zrobić, gdy mąż albo żona pije i nie chce o tym rozmawiać?",
     "Nie zaczynaj rozmowy, gdy bliska osoba jest pijana albo na kacu, i nie zaczynaj od oskarżeń. W przewodniku znajdziesz pięć zasad dobrej rozmowy i gotowe zdania na najczęstsze odpowiedzi: „Nie przesadzaj”, „Piję przez ciebie”, „To ostatni raz”. Jeśli rozmowa nie wychodzi, są też kroki, które działają bez zgody osoby pijącej."),
    ("Czy przewodnik jest też dla mnie, jeśli pije syn, córka, ojciec albo partnerka?",
     "Tak. Piszę do każdej bliskiej osoby: żony, męża, matki, ojca, dorosłego dziecka i rodzeństwa. Mechanizmy są te same, niezależnie od tego, kto pije."),
    ("Dorosły syn pije i mieszka ze mną. Co mogę zrobić?",
     "Nie masz obowiązku płacić za jego picie ani tłumaczyć go przed innymi. Zacznij od jednej granicy, której dasz radę dotrzymać, na przykład: nie daję gotówki. Możesz pomagać inaczej: kupić jedzenie albo opłacić konkretny rachunek. W przewodniku są gotowe zdania na taką rozmowę i kroki, które możesz zrobić bez jego zgody."),
    ("Dorosły syn po alkoholu jest agresywny. Co robić?",
     "Najpierw Twoje bezpieczeństwo. Gdy boisz się o siebie, wyjdź i dzwoń pod 112. Niebieska Linia dla osób doznających przemocy domowej: 800 120 002, bezpłatnie. Przemoc ze strony dorosłego dziecka to też przemoc i możesz ją zgłosić. W przewodniku jest rozdział o planie bezpieczeństwa."),
    ("Skąd mam wiedzieć, czy to już uzależnienie?",
     "W rozdziale 3 jest prosta lista sygnałów, po których rozpoznasz, czy picie bliskiej osoby to już uzależnienie. Lista nie zastępuje diagnozy, ale pomaga przestać zgadywać i zdecydować, co dalej."),
    ("Czy przewodnik zastąpi pomoc specjalisty?",
     "Nie. To poradnik, który porządkuje sytuację i daje konkretne kroki. W przewodniku znajdziesz też listę miejsc, gdzie rodzina może dostać bezpłatną pomoc: poradnie, grupy Al-Anon, telefony zaufania."),
    ("Jak dostanę przewodnik i czy mogę go wydrukować?",
     "Po zapłacie dostajesz plik PDF na maila od razu, o każdej porze. Przeczytasz go w telefonie, na komputerze albo wydrukujesz. Ma duży druk, a karty z końca przewodnika są przygotowane do wydruku."),
    ("Jak mogę zapłacić?",
     "BLIK-iem, kartą, Apple Pay albo Google Pay. Płatność jest jednorazowa, bez żadnej subskrypcji."),
]
eb_rozdz = ["Miłość, która coś kosztuje", "Maska tlenowa", "Czy to już uzależnienie?", "Alkohol w liczbach: skala i skutki",
            "Co picie bliskiej osoby robi z Tobą", "Trzy historie", "Czego nie robić, choć kusi", "Jak rozmawiać, żeby była szansa na usłyszenie",
            "Gotowe rozmowy, zdanie po zdaniu", "Granice i konsekwencje", "Pieniądze i sprawy praktyczne",
            "Gdy nie chce się leczyć: realne możliwości w Polsce", "Gdy podejmie leczenie", "Nawrót", "Bezpieczeństwo Twoje i dzieci",
            "Jak rozmawiać z dziećmi", "Ty za rok", "14 dni dla siebie", "Karty do wydruku"]
_img = lambda n, alt: f'<figure style="margin:0;flex:1 1 200px;max-width:260px"><div style="position:relative;border:1px solid #333;border-radius:6px;overflow:hidden;box-shadow:0 8px 24px rgba(0,0,0,.5)" oncontextmenu="return false"><img src="/grafiki/ebook/strona-{n}.webp" alt="{alt}" loading="lazy" width="480" height="679" draggable="false" style="width:100%;height:auto;display:block;pointer-events:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none"><div style="position:absolute;left:0;right:0;bottom:12%;text-align:center"><span style="background:#0b0b0b;color:#ffc629;font-weight:700;font-size:.9rem;padding:.4rem .8rem;border-radius:999px;border:1px solid #e0a800">🔒 Dalej w przewodniku</span></div><div style="position:absolute;inset:0"></div></div><figcaption style="font-size:.9rem;opacity:.8;margin-top:.4rem">{alt}</figcaption></figure>'
eb_body = f"""<section class="hero"><div class="wrap">{crumbs("Przewodnik dla rodziny")}
<div style="display:flex;gap:1.5rem 2.5rem;flex-wrap:wrap-reverse;align-items:center">
<div style="flex:1 1 320px">
<p class="kicker">Przewodnik psychoedukacyjny dla rodziny · PDF · 68 stron</p>
<p style="display:inline-block;margin:0 0 .8rem;padding:.35rem .9rem;border:1px solid #e0a800;border-radius:999px;color:#ffc629;font-weight:700">{"Premiera " + EBOOK_PREMIERA if EBOOK_PRZED else "Już dostępny · PDF od razu"}</p>
<h1>Pije i nie chce się leczyć. <em>Co może zrobić rodzina</em></h1>
<p class="lead">Pije mąż, żona, syn, córka, ojciec albo partner, a każda rozmowa kończy się kłótnią albo kolejną obietnicą? Ten przewodnik pokazuje krok po kroku, co możesz zrobić: dla bliskiej osoby i dla siebie. Bez lukru, bez teorii, z gotowymi zdaniami na trudne rozmowy.</p>
<div class="btns">{kup()}<a class="btn btn-ghost" href="#w-srodku">Zobacz, co jest w środku</a></div>
<p style="font-size:.95rem;opacity:.85">{"Przedsprzedaż: teraz nic nie płacisz. W dniu premiery dostaniesz link do zakupu." if EBOOK_PRZED else "Plik PDF od razu na maila · BLIK, karta, Apple Pay, Google Pay · duży druk"}</p>
</div>
<div style="flex:1 1 420px;margin:0 auto"><img src="/grafiki/ebook/ksiazka-scena.webp" alt="Ebook Pije i nie chce się leczyć. Co może zrobić rodzina – Marek Środziński, na tle otwartej książki" width="1200" height="780" style="width:100%;height:auto;mix-blend-mode:lighten"></div>
</div></div></section>

<section class="alt"><div class="wrap narrow">
{ikona("pytanie")}<h2>Czy to o Tobie?</h2>
<ul style="font-size:1.1rem;line-height:1.7">
<li>Liczysz butelki w koszu i sprawdzasz, czy w szafce czegoś nie ubyło.</li>
<li>„To ostatni raz” słyszysz tak często, że już w to nie wierzysz.</li>
<li>Tłumaczysz bliską osobę przed pracodawcą, rodziną i dziećmi, choć masz już dość.</li>
<li>Każda rozmowa o piciu kończy się awanturą albo milczeniem.</li>
<li>Boisz się, co będzie dalej, i nie wiesz, czy da się kogoś zmusić do leczenia.</li>
<li>Coraz częściej myślisz: „to przeze mnie”.</li>
</ul>
<p>Jeśli choć jedno zdanie brzmi znajomo, ten przewodnik jest dla Ciebie. To nie Twoja wina. Po prostu nikt Ci nie powiedział, jak się poruszać w tej sytuacji.</p>
</div></section>

<section id="dorosly-syn"><div class="wrap narrow">
<h2>Gdy pije dorosły syn albo dorosła córka</h2>
<p>Może trafiasz tu, bo w wyszukiwarkę wpisujesz: „toksyczny dorosły syn” albo „dorosły syn pije i mieszka z rodzicami”. Kochasz go, a jednocześnie masz dość. Pożycza pieniądze i nie oddaje. Obiecuje i nie dotrzymuje. Gdy odmawiasz, robi awanturę, a Tobie zostaje poczucie winy.</p>
<p>Jeśli za tym zachowaniem stoi alkohol, w przewodniku znajdziesz:</p>
<ul style="font-size:1.1rem;line-height:1.7">
<li>historię Krystyny, do której po rozwodzie wrócił dorosły syn i która swoją dobrocią płaciła za jego picie,</li>
<li>co zrobić, gdy syn alkoholik prosi o pieniądze, i jak pomagać inaczej niż gotówką,</li>
<li>gotowe zdania na rozmowę z bliską osobą, która pije i nie chce się leczyć,</li>
<li>jak postawić granice w domu i ich dotrzymać,</li>
<li>co robić, gdy dorosły syn robi się po alkoholu agresywny.</li>
</ul>
<p>Możesz kochać swoje dziecko i nie zgadzać się na to, co robi.</p>
</div></section>

<section><div class="wrap narrow">
{ikona("roznica")}<h2>Czym ten przewodnik różni się od innych książek</h2>
<p>O alkoholizmie w rodzinie napisano sporo. Część to podręczniki o współuzależnieniu pisane dla specjalistów. Część to tłumaczenia z innych krajów, gdzie obowiązują inne prawo i inne instytucje. Część to wspomnienia, które poruszają, ale nie mówią, co zrobić jutro rano. Ten przewodnik jest inny:</p>
<ol style="line-height:1.7">
<li><strong>Mówi, co zrobić, a nie tylko co się dzieje.</strong> Każdy rozdział kończy się konkretnym zadaniem do zrobienia.</li>
<li><strong>Daje gotowe słowa.</strong> Rozmowy zdanie po zdaniu, także odpowiedzi na „nie przesadzaj” i „piję przez ciebie”.</li>
<li><strong>Jest o polskich realiach.</strong> Gminna komisja, wniosek, sąd, poradnie, Niebieska Linia: co działa naprawdę i ile to trwa.</li>
<li><strong>Stawia Ciebie na równi z osobą, która pije.</strong> Jak w samolocie: najpierw zakładasz maskę tlenową sobie, potem pomagasz innym. Bez tego toną obie strony.</li>
<li><strong>Chroni dzieci i pieniądze.</strong> Plan bezpieczeństwa, rozmowa z dzieckiem dopasowana do wieku, zabezpieczenie konta.</li>
<li><strong>Da się go przeczytać w jeden wieczór.</strong> Duży druk, proste ilustracje w każdym rozdziale, karty do wydruku i plan na 14 dni.</li>
</ol>
</div></section>

<section class="alt"><div class="wrap narrow">
{ikona("zmiana")}<h2>Co się zmieni po przeczytaniu</h2>
<p>Nie obiecuję, że Twoja bliska osoba przestanie pić. Tego nie obieca Ci nikt uczciwy. Obiecuję, że skończy się Twoja bezradność.</p>
<ul style="line-height:1.7">
<li>Będziesz wiedzieć, czy to już uzależnienie, i przestaniesz zgadywać.</li>
<li>Przestaniesz robić rzeczy, które z dobrych chęci podtrzymują picie.</li>
<li>Będziesz mieć słowa na rozmowę, która nie kończy się awanturą.</li>
<li>Postawisz granice, których się dotrzymuje, a nie tylko grozi.</li>
<li>Będziesz wiedzieć, jak złożyć wniosek do gminnej komisji, jeśli zajdzie taka potrzeba.</li>
<li>Zabezpieczysz siebie, dzieci i domowe pieniądze.</li>
<li>Odzyskasz kawałek swojego życia: sen, spokój i ludzi, których od dawna nie widujesz.</li>
</ul>
<div class="btns">{kup()}</div>
</div></section>

<section id="w-srodku"><div class="wrap">
{ikona("srodek")}<h2>Zajrzyj do środka</h2>
<p>Fragmenty czterech stron. Całość znajdziesz w przewodniku.</p>
<div style="display:flex;gap:1.5rem;flex-wrap:wrap;justify-content:center">
{_img(17, "Alkohol w liczbach: Polska i świat")}{_img(32, "Gotowe rozmowy, zdanie po zdaniu")}{_img(42, "Gdy nie chce się leczyć: gminna komisja i sąd")}{_img(58, "14 dni dla siebie")}
</div>
<h2 style="margin-top:2.5rem">Spis treści</h2>
<ol class="narrow" style="line-height:1.7;margin:0 auto">{"".join(f"<li>{html.escape(r)}</li>" for r in eb_rozdz)}</ol>
<p class="narrow" style="margin:1rem auto 0">Do tego: wstęp, zakończenie i źródła danych (WHO, GUS, Krajowe Centrum Przeciwdziałania Uzależnieniom).</p>
</div></section>

<section class="alt"><div class="wrap narrow">
{ikona("autor")}<h2>Kto to napisał</h2>
<p>Nazywam się Marek Środziński. Prowadzę podcast i kanał na YouTube <strong>„KTO TY JESTEŚ?”</strong> o uzależnieniach, depresji i DDA. Mam certyfikat terapeuty środowiskowego, szkolenia z pracy z osobami uzależnionymi i DDA oraz pięć lat studiów z psychologii klinicznej.</p>
<p>Na co dzień spotykam się z rodzinami osób pijących i z dorosłymi dziećmi alkoholików. Ten przewodnik to odpowiedzi na pytania, które słyszę od nich najczęściej. Napisałem go tak, jak rozmawiam: wprost i bez oceniania.</p>
<p><a href="/o-mnie/">Więcej o mnie</a> · <a href="/dla-bliskich/">Pomoc dla bliskich</a></p>
</div></section>

<section id="kup"><div class="wrap narrow" style="text-align:center">
<img src="/grafiki/ebook/okladka-mala.webp" alt="Okładka przewodnika Pije i nie chce się leczyć. Co może zrobić rodzina" width="480" height="679" loading="lazy" draggable="false" style="width:220px;height:auto;margin:0 auto 1rem;display:block;box-shadow:0 18px 50px rgba(0,0,0,.7),0 0 0 1px #2a2a2a">
<div style="display:flex;justify-content:center">{ikona("kup")}</div><h2>Pije i nie chce się leczyć. Co może zrobić rodzina</h2>
<p class="amount" style="font-size:2.4rem;font-weight:700;margin:.3em 0">{EBOOK_CENA} zł</p>
<p style="color:#ffc629;font-weight:700;margin-top:0">{"Premiera " + EBOOK_PREMIERA if EBOOK_PRZED else "Już dostępny"}</p>
<p>Przewodnik psychoedukacyjny (PDF) · 68 stron · 19 rozdziałów · ilustracje · karty do wydruku · plan na 14 dni</p>
{przed_form() if EBOOK_PRZED else kup_blok()}
</div></section>

<section class="alt"><div class="wrap narrow">
{ikona("faq")}<h2>Najczęstsze pytania</h2>
{faq_html(EB_FAQ)}
</div></section>

<section><div class="wrap narrow">
<div class="crisis">{ikona("sos")}<h2>Jeśli jesteś w niebezpieczeństwie</h2><p>Gdy grozi Ci przemoc, dzwoń pod <a href="tel:112">112</a>. Niebieska Linia dla osób doznających przemocy domowej: <a href="tel:800120002">800 120 002</a> (bezpłatnie). Telefon zaufania dla dorosłych: <a href="tel:116123">116 123</a>.</p></div>
</div></section>
{CTA}"""
page("/pije-i-nie-chce-sie-leczyc/", "Pije i nie chce się leczyć – co może zrobić rodzina | przewodnik",
     "Mąż, żona, dorosły syn albo córka pije i nie chce się leczyć? Przewodnik krok po kroku: jak rozmawiać, stawiać granice, nie płacić za picie i chronić siebie.",
     eb_body, [breadcrumb_schema("/pije-i-nie-chce-sie-leczyc/", "Przewodnik dla rodziny"), faq_schema(EB_FAQ),
     {"@context": "https://schema.org", "@type": "Book", "name": "Pije i nie chce się leczyć. Co może zrobić rodzina",
      "author": {"@type": "Person", "name": "Marek Środziński", "url": DOMAIN + "/o-mnie/"}, "inLanguage": "pl", "bookFormat": "https://schema.org/EBook",
      "numberOfPages": 68, "image": DOMAIN + "/grafiki/ebook/okladka.jpg", "url": DOMAIN + "/pije-i-nie-chce-sie-leczyc/",
      "offers": {"@type": "Offer", "price": EBOOK_CENA, "priceCurrency": "PLN", "availability": "https://schema.org/PreOrder" if EBOOK_PRZED else "https://schema.org/InStock", "availabilityStarts": "2026-12-26", "url": DOMAIN + "/pije-i-nie-chce-sie-leczyc/"}}],
     noindex=not EBOOK_PUBLICZNY, image=DOMAIN + "/grafiki/ebook/og.jpg")



page("/pije-i-nie-chce-sie-leczyc/dziekuje/", "Dziękuję – zapis potwierdzony", "Potwierdzenie zapisu.", f"""<section class="hero"><div class="wrap narrow">
<p class="kicker">Zapis potwierdzony</p>
<h1>Dziękuję! <em>Jesteś na liście</em></h1>
{f'<p class="lead">W dniu premiery, {EBOOK_PREMIERA}, wyślę Ci maila z linkiem do zakupu przewodnika „Pije i nie chce się leczyć. Co może zrobić rodzina”.</p>' if EBOOK_PRZED else f'<p class="lead">Przewodnik „Pije i nie chce się leczyć. Co może zrobić rodzina” jest już dostępny. Nie musisz czekać na maila.</p><div class="btns">{kup()}</div>'}
<p>Jeśli chcesz porozmawiać o swojej sytuacji już teraz, umów się na bezpłatną, 15-minutową rozmowę.</p>
<div class="btns">{book("Umów bezpłatną rozmowę (15 min)")}<a class="btn btn-ghost" href="/dla-bliskich/">Pomoc dla bliskich</a></div>
</div></section>""", noindex=True)


page("/nie-licz-mnie/", "Wyłącz liczenie tego urządzenia", "Ustawienie dla właściciela strony.", """<section class="hero"><div class="wrap narrow">
<h1>Liczenie wizyt na tym urządzeniu</h1>
<p class="lead" id="nl-stan">Sprawdzam…</p>
<div class="btns"><button class="btn" type="button" id="nl-wylacz">Nie licz tego urządzenia</button><button class="btn btn-ghost" type="button" id="nl-wlacz">Licz ponownie</button></div>
<p>Ustawienie działa w tej przeglądarce na tym urządzeniu. Zrób to na każdym telefonie i komputerze, z którego wchodzisz na stronę.</p>
</div></section>
<script>
(function(){var s=document.getElementById("nl-stan");function pokaz(){var w=false;try{w=localStorage.getItem("kt-nie-licz")==="1"}catch(e){}s.textContent=w?"To urządzenie NIE jest liczone w statystykach.":"To urządzenie jest liczone w statystykach.";}
document.getElementById("nl-wylacz").onclick=function(){try{localStorage.setItem("kt-nie-licz","1")}catch(e){}pokaz()};
document.getElementById("nl-wlacz").onclick=function(){try{localStorage.removeItem("kt-nie-licz")}catch(e){}pokaz()};pokaz();})();
</script>""", noindex=True)

# ---------------------------------------------------------------- PLIKI POMOCNICZE
paths = ["/", "/alkohol/", "/benzodiazepiny/", "/depresja/", "/dda/", "/dla-bliskich/", "/grupa-wsparcia/", "/poradnik/", "/o-mnie/", "/jak-pracuje/", "/blog/"] + [f"/{p['slug']}/" for p in BLOG] + ((["/odcinki/"] + ODC_PATHS) if ODCINKI_PUBLICZNE else []) + ["/polityka-prywatnosci/"] + (["/licznik-trzezwosci/"] if LICZNIK_PUBLICZNY else []) + (["/czy-moje-picie-to-problem/"] if TEST_PUBLICZNY else []) + (["/pije-i-nie-chce-sie-leczyc/"] if EBOOK_PUBLICZNY else [])
today = datetime.date.today().isoformat()
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in paths:
        f.write(f"  <url><loc>{DOMAIN}{p}</loc><lastmod>{today}</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nDisallow: /cache/\nDisallow: /nie-licz-mnie/\nSitemap: {DOMAIN}/sitemap.xml\n" + (f"Sitemap: {DOMAIN}/sitemap-wideo.xml\n" if ODCINKI_PUBLICZNE else ""))
print("Gotowe:", len(paths), "stron")
