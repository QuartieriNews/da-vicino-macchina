import json,urllib.request,time,os,sys
UA="QN-davicino/0.1 (hyperlocal news video; contact riccardobenvenuti) python-urllib"
C=json.load(open("dl/commons.json")); ch=json.load(open("dl/chosen.json")) if os.path.exists("dl/chosen.json") else {}
for a in sys.argv[1:]:
    k,s=a.split("=",1); t=[t for t in C if s in t]
    if not t: print("MISS",k,flush=True); continue
    v=C[t[0]]; fn=f"dl/img/{k}.jpg"; ch[k]={**v,"title":t[0]}
    json.dump(ch,open("dl/chosen.json","w"),ensure_ascii=False,indent=1)
    if os.path.exists(fn) and os.path.getsize(fn)>0: continue
    u=v["url"]; name=u.rsplit("/",1)[1]; w=1920 if v["w"]>1920 else 1280 if v["w"]>1280 else None
    tu=(u.replace("upload.wikimedia.org","thumb.wikimedia.org").replace("/commons/","/commons/thumb/")+f"/{w}px-{name}?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail") if w else u
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(tu,headers={"User-Agent":UA}),timeout=40) as r: b=r.read()
            open(fn,"wb").write(b); print("ok",k,len(b),flush=True); break
        except Exception as e: print("ERR",k,str(e)[:70],flush=True); time.sleep(10)
    time.sleep(4)
