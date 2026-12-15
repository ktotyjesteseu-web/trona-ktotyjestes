"""Wysyła zaakceptowane posty z posty_social.json do Buffera (Buffer sam je publikuje o ustalonej godzinie).
Posty: [{"id": "...", "kiedy": "2026-12-17T19:00:00+01:00", "tekst": "...", "obraz": "https://...(opcjonalnie)",
         "kanaly": ["facebook", "instagram"](opcjonalnie, domyślnie facebook)}]
Stan wysłanych: buffer_wyslane.json.  Wymaga sekretu BUFFER_API_KEY.  TRYB=kanaly – tylko wypisz kanały i schemat."""
import json, os, sys, datetime, urllib.request, urllib.error

API = "https://api.buffer.com"
POSTY, STAN = "posty_social.json", "buffer_wyslane.json"
DNI_NAPRZOD = int(os.environ.get("DNI_NAPRZOD", "12"))   # darmowy plan: max 10 zaplanowanych na kanał

def gql(query, variables=None):
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    r = urllib.request.Request(API, data=body, headers={"Content-Type": "application/json",
                               "Authorization": "Bearer " + os.environ["BUFFER_API_KEY"]})
    try:
        with urllib.request.urlopen(r, timeout=60) as f:
            out = json.loads(f.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"Buffer HTTP {e.code}: {e.read().decode('utf-8','replace')[:500]}")
    if out.get("errors"):
        raise RuntimeError(json.dumps(out["errors"], ensure_ascii=False)[:800])
    return out["data"]

def kanaly():
    orgs = gql("query { account { organizations { id name } } }")["account"]["organizations"]
    wynik = []
    for o in orgs:
        ch = gql("query($id: OrganizationId!) { channels(input: {organizationId: $id}) { id service name displayName } }",
                 {"id": o["id"]})["channels"]
        wynik += ch
    return wynik

def main():
    if os.environ.get("TRYB") == "kanaly":
        for c in kanaly():
            print(c)
        t = gql('query { __type(name: "CreatePostInput") { inputFields { name type { name kind ofType { name kind } } } } }')
        print(json.dumps(t, ensure_ascii=False))
        print(json.dumps(gql('query { __type(name: "CreatePostInput") { inputFields { name type { kind ofType { kind name ofType { kind name ofType { name } } } } } } }'), ensure_ascii=False))
        print(json.dumps(gql('query { __type(name: "ShareMode") { enumValues { name } } }')))
        m = gql('query { __schema { mutationType { fields { name args { name type { name ofType { name } } } } } } }')
        print("MUTACJE", json.dumps([f["name"] + str([a["name"] for a in f["args"]]) for f in m["__schema"]["mutationType"]["fields"] if "ost" in f["name"]], ensure_ascii=False))
        for e in ("PostTypeFacebook", "PostType"):
            print(e, json.dumps(gql('query($n:String!){ __type(name:$n){ enumValues { name } } }', {"n": e})))
        print("LinkAttachmentInput", json.dumps(gql('query { __type(name: "LinkAttachmentInput") { inputFields { name type { kind name ofType { name } } } } }')))
        for typ in ("AssetInput", "PostInputMetaData", "InstagramPostMetadataInput", "FacebookPostMetadataInput"):
            try:
                print(typ, json.dumps(gql('query($n:String!){ __type(name:$n){ inputFields { name type { name kind ofType { name } } } } }', {"n": typ}), ensure_ascii=False))
            except Exception as e:
                print(typ, e)
        return
    posty = json.load(open(POSTY, encoding="utf-8")) if os.path.exists(POSTY) else []
    stan = json.load(open(STAN, encoding="utf-8")) if os.path.exists(STAN) else {}
    teraz = datetime.datetime.now(datetime.timezone.utc)
    mapa = {}
    for c in kanaly():
        mapa.setdefault(c["service"].lower(), c["id"])
    print("Kanały w Bufferze:", ", ".join(mapa))
    for p in posty:
        if p.get("usun"):
            for k in p.get("kanaly", ["facebook"]):
                klucz = f'{p["id"]}:{k}'
                if klucz in stan and stan[klucz] != "usuniety":
                    try:
                        r = gql("""mutation($input: DeletePostInput!) { deletePost(input: $input) { __typename } }""", {"input": {"id": stan[klucz]}})
                        stan[klucz] = "usuniety"; print("Usunięto z Buffera", klucz, r)
                    except RuntimeError as e:
                        print("Błąd usuwania", klucz, e)
                elif klucz not in stan:
                    stan[klucz] = "usuniety"
            continue
        kiedy = datetime.datetime.fromisoformat(p["kiedy"]).astimezone(datetime.timezone.utc)
        if kiedy < teraz + datetime.timedelta(minutes=10) or kiedy > teraz + datetime.timedelta(days=DNI_NAPRZOD):
            continue
        for k in p.get("kanaly", ["facebook"]):
            klucz = f'{p["id"]}:{k}'
            if klucz in stan:
                continue
            if k not in mapa:
                print("Brak kanału w Bufferze:", k); continue
            inp = {"text": p["tekst"], "channelId": mapa[k], "schedulingType": "automatic",
                   "mode": "customScheduled", "dueAt": kiedy.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                   "needsApproval": False, "assets": []}
            if p.get("obraz"):
                inp["assets"] = [{"image": {"url": p["obraz"]}}]
            if p.get("wideo"):
                v = {"url": p["wideo"]}
                if p.get("miniatura"): v["thumbnailUrl"] = p["miniatura"]
                inp["assets"] = [{"video": v}]
                inp["metadata"] = {"facebook": {"type": "reel"}} if k == "facebook" else \
                                  {"instagram": {"type": "reel", "shouldShareToFeed": True}} if k == "instagram" else {}
                if not inp["metadata"]: del inp["metadata"]
            elif k == "instagram":
                if not p.get("obraz"):
                    print("Instagram wymaga obrazu – pomijam", klucz); continue
                inp["metadata"] = {"instagram": {"type": "post", "shouldShareToFeed": True}}
            if k == "facebook" and not p.get("wideo"):
                fb = {"type": "post"}
                if p.get("link") and not p.get("obraz"):
                    fb["linkAttachment"] = {"url": p["link"]}
                inp["metadata"] = {"facebook": fb}
            q = """mutation($input: CreatePostInput!) { createPost(input: $input) {
                     ... on PostActionSuccess { post { id dueAt } } ... on MutationError { message } } }"""
            try:
                r = gql(q, {"input": inp})["createPost"]
            except RuntimeError as e:
                print("Błąd", klucz, e)
                if p.get("wideo"):
                    print("VideoAssetInput", json.dumps(gql('query { __type(name: "VideoAssetInput") { inputFields { name type { name kind ofType { name } } } } }')))
                continue
            if "post" in r:
                stan[klucz] = r["post"]["id"]; print("Zaplanowano", klucz, r["post"]["dueAt"])
            else:
                print("Buffer odrzucił", klucz, r.get("message"))
    json.dump(stan, open(STAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
