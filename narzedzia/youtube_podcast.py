"""Podcast na YouTube / YouTube Music = playlista oznaczona jako podcast.
Bez USTAW: tylko podgląd. USTAW=1: tytuł, opis, okładka 1:1 z plany/yt-podcast.json."""
import json, os, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
API=y.API; t=y.access_token(); C=json.load(open("plany/yt-podcast.json")) if os.path.exists("plany/yt-podcast.json") else {}
def pobierz(u):
    try: return y.req(u,token=t)
    except urllib.error.HTTPError as e: return {"BLAD":e.code,"tresc":e.read().decode()[:400]}
def obraz(pid): return pobierz(API+f"playlistImages?part=snippet&parent=playlists%2F{pid}") if False else pobierz(API+f"playlistImages?part=snippet&playlistId={pid}")
def pokaz():
    P=y.req(API+"playlists?part=snippet,status,contentDetails&mine=true&maxResults=50",token=t)["items"]
    for p in P:
        s=p["snippet"]; print("PLAYLISTA",p["id"],json.dumps(p["status"]),p["contentDetails"]["itemCount"],s["title"],s.get("defaultLanguage"))
        if p["status"].get("podcastStatus")=="enabled" or p["id"]==C.get("playlista"):
            print("OPIS:",s["description"]); print("MINIATURY:",json.dumps(s["thumbnails"])); print("OBRAZ:",json.dumps(obraz(p["id"])))
            L,n=[], ""
            while n is not None:
                r=y.req(API+f"playlistItems?part=snippet,status,contentDetails&playlistId={p['id']}&maxResults=50"+(f"&pageToken={n}" if n else ""),token=t); L+=r["items"]; n=r.get("nextPageToken")
            for x in L: print("  ",x["snippet"]["position"],x["contentDetails"]["videoId"],x["status"]["privacyStatus"],x["snippet"]["title"])
    return {p["id"]:p for p in P}
P=pokaz()
if os.environ.get("USTAW")=="1":
    pid=C["playlista"]; p=P[pid]
    sn={"title":C["tytul"],"description":C["opis"],"defaultLanguage":"pl"}
    y.req(API+"playlists?part=snippet,status",json.dumps({"id":pid,"snippet":sn,"status":{"privacyStatus":"public","podcastStatus":"enabled"}}).encode(),t,"PUT"); print("OPIS USTAWIONY")
    ist=obraz(pid).get("items",[]); img=open(C["okladka"],"rb").read(); m={"snippet":{"playlistId":pid,"type":"hero"}}
    if ist: m["id"]=ist[0]["id"]
    b=b"--ktj\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n"+json.dumps(m).encode()+b"\r\n--ktj\r\nContent-Type: image/jpeg\r\n\r\n"+img+b"\r\n--ktj--"
    q=urllib.request.Request("https://youtube.googleapis.com/upload/youtube/v3/playlistImages?part=snippet&uploadType=multipart",data=b,method="PUT" if ist else "POST",headers={"Authorization":"Bearer "+t,"Content-Type":"multipart/related; boundary=ktj"})
    try: print("OKLADKA",urllib.request.urlopen(q).read().decode())
    except urllib.error.HTTPError as e: print("BLAD OKLADKI",e.code,e.read().decode()[:600]); 
    print("--- PO ---"); pokaz()
