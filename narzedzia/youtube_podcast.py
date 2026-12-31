"""Podcast na YouTube / YouTube Music = playlista oznaczona jako podcast.
Bez USTAW: tylko podgląd. USTAW=1: tytuł, opis, okładka 1:1 z plany/yt-podcast.json."""
import json, os, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
API=y.API; t=y.access_token(); C=json.load(open("plany/yt-podcast.json")) if os.path.exists("plany/yt-podcast.json") else {}
def pobierz(u):
    try: return y.req(u,token=t)
    except RuntimeError as e: return {"BLAD":1,"tresc":str(e)}
def obraz(pid):
    w={}
    for u in (f"parent=channels/UCNusieepc7t_GyHy7hBfenw/playlists/{pid}",f"parent={pid}",f"parent=playlists/{pid}"):
        w=pobierz(API+"playlistImages?part=snippet&"+u)
        if "BLAD" not in w: return w
        print("PROBA",u,w["tresc"].replace(chr(10)," ")[:300])
    return w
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
import base64
print("STARA64",base64.b64encode(urllib.request.urlopen(f"https://i.ytimg.com/pl_c/{C['playlista']}/studio_square_thumbnail.jpg").read()).decode())
if os.environ.get("USTAW")=="1":
    pid=C["playlista"]; p=P[pid]
    sn={"title":C["tytul"],"description":C["opis"],"defaultLanguage":"pl"}
    y.req(API+"playlists?part=snippet,status",json.dumps({"id":pid,"snippet":sn,"status":{"privacyStatus":"public","podcastStatus":"enabled"}}).encode(),t,"PUT"); print("OPIS USTAWIONY")
    ist=obraz(pid).get("items",[]); img=open(C["okladka"],"rb").read(); m={"snippet":{"playlistId":pid,"type":"hero"}}
    if ist: m={"id":ist[0]["id"]}  # update: samo id, bez snippet i bez part
    b=b"--ktj\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n"+json.dumps(m).encode()+b"\r\n--ktj\r\nContent-Type: image/jpeg\r\n\r\n"+img+b"\r\n--ktj--"
    q=urllib.request.Request("https://youtube.googleapis.com/upload/youtube/v3/playlistImages?uploadType=multipart"+("" if ist else "&part=snippet"),data=b,method="PUT" if ist else "POST",headers={"Authorization":"Bearer "+t,"Content-Type":"multipart/related; boundary=ktj"})
    try: print("OKLADKA",urllib.request.urlopen(q).read().decode())
    except urllib.error.HTTPError as e: print("BLAD OKLADKI",e.code,e.read().decode()[:600]); 
    for v in C.get("usun_z_playlisty",[]):
        for x in y.req(API+f"playlistItems?part=id&playlistId={pid}&videoId={v}",token=t)["items"]:
            urllib.request.urlopen(urllib.request.Request(API+"playlistItems?id="+x["id"],method="DELETE",headers={"Authorization":"Bearer "+t})); print("Z PLAYLISTY ZDJETY (film zostaje)",v)
    print("--- PO ---"); pokaz()
