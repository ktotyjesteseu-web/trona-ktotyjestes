"""Generuje www/podcast/rss.xml z podcast.json (odcinki) i www/podcast/*.mp3.
Odcinek: {"id": YouTube id, "plik": "ID.mp3", "dodano": ISO}. Tytuł, opis i data z transkrypcje/<id>.json."""
import json, os, re, subprocess, html, email.utils, datetime
D = "https://ktotyjestes.eu"
P = json.load(open("podcast.json", encoding="utf-8"))
LISTA = {x["id"]: x for x in json.load(open("podcast_odcinki.json", encoding="utf-8"))}
def czysc(opis):
    out = []
    for l in opis.split("\n"):
        if re.search(r"patronite|buycoffee|wesprzyj", l, re.I): continue
        out.append(l)
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    return t
items = []
for o in sorted(P["odcinki"], key=lambda o: o["data"], reverse=True):
    meta = LISTA[o["id"]]
    tytul = re.sub(r"\s*[-–|]\s*(Alkoholizm\s*[-–]\s*)?KTO TY JESTEŚ\??\s*$", "", meta["tytul"]).strip()
    opis = czysc(meta.get("opis", "")) + f"\n\nOdcinek wideo: https://youtu.be/{o['id']}\nStrona: {D}"
    sciezka = f"www/podcast/{o['plik']}"
    rozm = os.path.getsize(sciezka)
    dl = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sciezka]).strip())
    data = email.utils.format_datetime(datetime.datetime.fromisoformat(o["data"].replace("Z", "+00:00")))
    e = html.escape
    items.append(f"""  <item>
   <title>{e(tytul)}</title>
   <description><![CDATA[{opis.replace(chr(10), '<br>')}]]></description>
   <itunes:summary>{e(opis)}</itunes:summary>
   <link>https://youtu.be/{o['id']}</link>
   <guid isPermaLink="false">ktotyjestes-{o['id']}</guid>
   <pubDate>{data}</pubDate>
   <enclosure url="{D}/podcast/{o['plik']}" length="{rozm}" type="audio/mpeg"/>
   <itunes:image href="{D}/podcast/img/{o['id']}.jpg"/>
   <itunes:duration>{int(dl)}</itunes:duration>
   <itunes:explicit>false</itunes:explicit>
   <itunes:episodeType>full</itunes:episodeType>
  </item>""")
e = html.escape
rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:podcast="https://podcastindex.org/namespace/1.0">
 <channel>
  <title>{e(P['tytul'])}</title>
  <link>{D}</link>
  <atom:link href="{D}/podcast/rss.xml" rel="self" type="application/rss+xml"/>
  <language>pl</language>
  <description>{e(P['opis'])}</description>
  <itunes:summary>{e(P['opis'])}</itunes:summary>
  <itunes:author>{e(P['autor'])}</itunes:author>
  <itunes:owner><itunes:name>{e(P['autor'])}</itunes:name><itunes:email>{P['email']}</itunes:email></itunes:owner>
  <itunes:image href="{D}/podcast/okladka.jpg"/>
  <image><url>{D}/podcast/okladka.jpg</url><title>{e(P['tytul'])}</title><link>{D}</link></image>
  <itunes:category text="Health &amp; Fitness"><itunes:category text="Mental Health"/></itunes:category>
  <itunes:explicit>false</itunes:explicit>
  <itunes:type>episodic</itunes:type>
  <podcast:locked>no</podcast:locked>
  <copyright>© Marek Środziński</copyright>
{chr(10).join(items)}
 </channel>
</rss>
"""
open("www/podcast/rss.xml", "w", encoding="utf-8").write(rss)
print("RSS:", len(items), "odcinków")
