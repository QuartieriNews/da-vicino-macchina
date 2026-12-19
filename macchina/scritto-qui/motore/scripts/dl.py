import json,urllib.request,urllib.parse,time,os,sys
UA="QN-davicino/0.1 (hyperlocal news video; contact riccardobenvenuti) python-urllib"
def get(u,raw=False):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=40) as r:
                b=r.read(); return b if raw else json.loads(b)
        except Exception as e: print("  retry",str(e)[:80]); time.sleep(6+6*k)
C=json.load(open("dl/commons.json"))
ch=json.load(open("dl/chosen.json")) if os.path.exists("dl/chosen.json") else {}
for a in sys.argv[1:]:
    k,s=a.split("=",1)
    t=[t for t in C if s in t]
    if not t: print("MISS",k); continue
    v=C[t[0]]; fn=f"dl/img/{k}.jpg"; ch[k]={**v,"title":t[0]}
    if os.path.exists(fn): continue
    d=get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","titles":t[0],"prop":"imageinfo","iiprop":"url","iiurlwidth":1920,"format":"json"}))
    try:
        ii=list(d["query"]["pages"].values())[0]["imageinfo"][0]; tu=ii.get("thumburl") or ii["url"]
        b=get(tu,True); open(fn,"wb").write(b); print("ok",k,len(b),ii.get("thumbwidth"),ii.get("thumbheight"))
    except Exception as e: print("ERR",k,e)
    time.sleep(2.5)
json.dump(ch,open("dl/chosen.json","w"),ensure_ascii=False,indent=1)
