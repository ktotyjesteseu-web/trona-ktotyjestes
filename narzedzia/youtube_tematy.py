"""Badanie tematów: HASLA (|) -> podpowiedzi YouTube (PL); SZUKAJ (|) -> polskie filmy z 12 mies. wg wyświetleń."""
import json, os, sys, urllib.request, urllib.parse, datetime as d, time
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
for h in [x for x in os.environ.get("HASLA","").split("|") if x]:
    try:
        r=urllib.request.urlopen("https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=pl&gl=PL&q="+urllib.parse.quote(h),timeout=20); print("PODP",h,"=>"," ; ".join(json.loads(r.read().decode(r.headers.get_content_charset() or "utf-8"))[1]))
    except Exception as e: print("PODP",h,"BLAD",e)
    time.sleep(.3)
t=y.access_token(); od=(d.datetime.utcnow()-d.timedelta(days=int(os.environ.get("DNI") or 365))).strftime("%Y-%m-%dT00:00:00Z")
for s in [x for x in os.environ.get("SZUKAJ","").split("|") if x]:
    q=y.req(y.API+"search?part=id&type=video&maxResults=25&relevanceLanguage=pl&regionCode=PL&order=relevance&publishedAfter="+od+"&q="+urllib.parse.quote(s),token=t); ids=[i["id"]["videoId"] for i in q["items"]]
    V=y.req(y.API+"videos?part=snippet,statistics,contentDetails&id="+",".join(ids),token=t)["items"] if ids else []
    V=[v for v in V if "M" in v["contentDetails"]["duration"] and not v["contentDetails"]["duration"].startswith(("PT1M","PT2M"))]
    c={x["id"]:x["statistics"].get("subscriberCount") for x in y.req(y.API+"channels?part=statistics&id="+",".join({v["snippet"]["channelId"] for v in V}),token=t)["items"]} if V else {}
    print("SZUKAJ",s)
    for v in sorted(V,key=lambda v:-int(v["statistics"].get("viewCount",0)))[:9]: print("   ",v["statistics"].get("viewCount"),"| sub",c.get(v["snippet"]["channelId"]),"|",v["snippet"]["publishedAt"][:10],"|",v["snippet"].get("defaultAudioLanguage"),"|",v["snippet"]["title"][:90],"|",v["snippet"]["channelTitle"])
