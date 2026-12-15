"""Zgłasza adresy z www/sitemap.xml do IndexNow (Bing, Yandex, Seznam i inne)."""
import json, re, urllib.request
KEY = "745553c3f4774cdbb2257c3de833a04e"
urls = re.findall(r"<loc>([^<]+)</loc>", open("www/sitemap.xml", encoding="utf-8").read())
body = json.dumps({"host": "ktotyjestes.eu", "key": KEY, "keyLocation": f"https://ktotyjestes.eu/{KEY}.txt", "urlList": urls}).encode()
r = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(r, timeout=30) as f: print("IndexNow", f.status, len(urls), "adresów")
except urllib.error.HTTPError as e: print("IndexNow błąd", e.code, e.read()[:300])
