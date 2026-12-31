"""ID=film; PLIK=jpg w repo -> ustawia miniaturę; drukuje stan."""
import json, os, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
t=y.access_token(); i=os.environ["ID"]; b=open(os.environ["PLIK"],"rb").read()
q=urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={i}&uploadType=media",data=b,method="POST",headers={"Authorization":"Bearer "+t,"Content-Type":"image/jpeg"})
try: print("MINIATURA OK",json.dumps(json.load(urllib.request.urlopen(q)))[:900])
except urllib.error.HTTPError as e: print("BLAD",e.code,e.read().decode()[:500]); sys.exit(1)
v=y.req(y.API+"videos?part=snippet,status&id="+i,token=t)["items"][0]; print("STAN",v["snippet"]["title"],v["status"]["privacyStatus"],v["status"].get("publishAt"))
