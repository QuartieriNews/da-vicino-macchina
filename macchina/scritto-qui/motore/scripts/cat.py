import json,sys,time,urllib.parse,urllib.request,re
sys.path.insert(0,"/home/claude/scritto-qui/scripts")
UA="QN-davicino/0.1 (hyperlocal news video; contact riccardobenvenuti) python-urllib"
def api(p):
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p)
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=30) as r: return json.load(r)
        except Exception as e: time.sleep(5+5*k)
    return {}
strip=lambda s: re.sub(r"<[^>]+>","",s or "").strip()
out=json.load(open("dl/commons.json"))
seen=set(); todo=["Category:Garbatella"]; depth={"Category:Garbatella":0}
while todo:
    c=todo.pop(0)
    if c in seen: continue
    seen.add(c)
    d=api({"action":"query","list":"categorymembers","cmtitle":c,"cmtype":"subcat","cmlimit":100,"format":"json"})
    subs=[m["title"] for m in d.get("query",{}).get("categorymembers",[])]
    print("CAT",c,"->",len(subs),file=sys.stderr)
    if depth[c]<1:
        for s in subs: depth.setdefault(s,depth[c]+1); todo.append(s)
    time.sleep(1.2)
    d=api({"action":"query","generator":"categorymembers","gcmtitle":c,"gcmtype":"file","gcmlimit":150,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiextmetadatafilter":"Artist|LicenseShortName|ImageDescription|DateTimeOriginal","format":"json"})
    for p in (d.get("query",{}).get("pages",{}) or {}).values():
        if "imageinfo" not in p: continue
        ii=p["imageinfo"][0]; em=ii.get("extmetadata",{})
        if ii["width"]<1400 or not p["title"].lower().endswith((".jpg",".jpeg",".png")): continue
        out[p["title"]]={"w":ii["width"],"h":ii["height"],"url":ii["url"],"page":ii["descriptionurl"],"artist":strip(em.get("Artist",{}).get("value"))[:60],"lic":em.get("LicenseShortName",{}).get("value"),"desc":strip(em.get("ImageDescription",{}).get("value"))[:110],"date":strip(em.get("DateTimeOriginal",{}).get("value"))[:12],"q":c}
    time.sleep(1.2)
json.dump(out,open("dl/commons.json","w"),ensure_ascii=False,indent=1)
for i,(t,v) in enumerate(out.items()):
    if v["q"].startswith("Category"): print(i,t[5:62],"|",v["w"],"x",v["h"],"|",v["lic"],"|",v["artist"][:18],"|",v["q"][9:30],"|",v["desc"][:60].replace("\n"," "))
