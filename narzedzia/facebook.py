"""Publikuje na stronie Facebook „Kto ty jesteś?” posty do nowych artykułów z blog_posts.json
(pole "fb" = treść posta zaakceptowana przez Marka). Każdy artykuł tylko raz – lista w fb_opublikowane.json.
Wymaga sekretu FB_PAGE_TOKEN (token strony z uprawnieniem pages_manage_posts)."""
import json, os, time, urllib.request, urllib.parse

DOMAIN = "https://ktotyjestes.eu"
posts = json.load(open("blog_posts.json", encoding="utf-8"))
log_file = "fb_opublikowane.json"
done = json.load(open(log_file, encoding="utf-8")) if os.path.exists(log_file) else {}
token = os.environ["FB_PAGE_TOKEN"]
changed = False
for p in posts:
    if not p.get("fb") or p["slug"] in done:
        continue
    url = f"{DOMAIN}/{p['slug']}/"
    for _ in range(20):                       # poczekaj, aż artykuł będzie na serwerze
        try:
            if urllib.request.urlopen(url, timeout=20).status == 200: break
        except Exception: pass
        time.sleep(15)
    # odśwież podgląd linku na Facebooku (tytuł, miniatura)
    try:
        urllib.request.urlopen(urllib.request.Request("https://graph.facebook.com/v21.0/",
            data=urllib.parse.urlencode({"id": url, "scrape": "true", "access_token": token}).encode()), timeout=60)
    except Exception as e: print("Scrape:", e)
    data = urllib.parse.urlencode({"message": p["fb"], "link": url, "access_token": token}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://graph.facebook.com/v21.0/me/feed", data=data), timeout=60) as f:
        res = json.loads(f.read())
    print("Opublikowano na Facebooku:", p["slug"], res.get("id"))
    done[p["slug"]] = res.get("id"); changed = True
if changed:
    json.dump(done, open(log_file, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Facebook – gotowe")
