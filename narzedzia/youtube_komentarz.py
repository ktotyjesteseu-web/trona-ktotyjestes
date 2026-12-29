"""Jeden komentarz pod filmem ID, tresc z pliku PLIK. Nie dodaje drugiego, jesli kanal juz skomentowal."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import youtube_opisy as y
API=y.API; t=y.access_token(); i=os.environ["ID"]; k=y.req(API+"channels?part=id&mine=true",token=t)["items"][0]["id"]
for c in y.req(API+f"commentThreads?part=snippet&videoId={i}&maxResults=50",token=t).get("items",[]):
    if c["snippet"]["topLevelComment"]["snippet"].get("authorChannelId",{}).get("value")==k: print("JUZ JEST",c["id"]); sys.exit()
r=y.req(API+"commentThreads?part=snippet",json.dumps({"snippet":{"videoId":i,"topLevelComment":{"snippet":{"textOriginal":open(os.environ["PLIK"]).read().strip()}}}}).encode(),t); print("KOMENTARZ",r["id"])
