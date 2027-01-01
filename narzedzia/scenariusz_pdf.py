"""Scenariusz txt -> PDF do czytania i do ElevenReader: duży druk, bez numerów stron i nagłówków (lektor by je czytał).
[long pause] = pauza dla lektora (Eleven v4) i znak dla Marka. python3 narzedzia/scenariusz_pdf.py we.txt wy.pdf "Tytuł" """
import sys, html
from playwright.sync_api import sync_playwright
t=open(sys.argv[1]).read().strip(); cz=[c.strip() for c in t.split("\n\n-\n\n")]; b=""
for c in cz:
    b+="<section>"+"".join(f'<p class="{"pa" if a.strip()=="[long pause]" else ""}">{html.escape(a.strip())}</p>' for a in c.split("\n\n"))+"</section>"
H=f'''<html lang="pl"><head><meta charset="utf-8"><title>{html.escape(sys.argv[3])}</title><style>@page{{size:A4;margin:20mm 20mm}}body{{font:17pt/1.5 "Source Sans 3",sans-serif;color:#000;margin:0}}
p{{margin:0 0 .6em;break-inside:avoid;orphans:3;widows:3}}section{{padding-top:.9em;margin-top:1.1em;border-top:2.5px solid #000}}section:first-child{{border:0;margin:0;padding:0}}.pa{{font-weight:800;border-left:9px solid #000;padding-left:.5em;margin:.9em 0;break-before:avoid}}</style></head><body>{b}</body></html>'''
with sync_playwright() as p:
    g=p.chromium.launch(executable_path="/usr/bin/google-chrome"); s=g.new_page(); s.set_content(H); s.wait_for_timeout(500); s.pdf(path=sys.argv[2],prefer_css_page_size=True,tagged=True); g.close()
