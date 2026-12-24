#!/usr/bin/env python3
"""commons.py <cartella> : legge da stdin «nome|Titolo del file.jpg», scarica una miniatura standard e scrive foto.json con autore, licenza e pagina."""
import sys,json,os,re,urllib.parse; sys.path.insert(0,'/home/claude/lab/src')
import wm
d=sys.argv[1]; J=d+"/foto.json"; D=json.load(open(J)) if os.path.exists(J) else {}
wm.login(); cl=lambda m,k: re.sub(r"\s+"," ",re.sub("<[^>]+>","",m.get(k,{}).get("value",""))).strip()
for r in sys.stdin.read().strip().splitlines():
    n,t=r.split("|",1)
    if n in D and os.path.exists(f"{d}/{n}.jpg"): continue
    q={"action":"query","titles":"File:"+t,"prop":"imageinfo","iiprop":"url|size|mime|extmetadata","format":"json"}
    p=list(wm.get(wm.API+"?"+urllib.parse.urlencode(q))["query"]["pages"].values())[0]
    if "imageinfo" not in p: print("NON TROVATO",t); continue
    w=p["imageinfo"][0]["width"]; tw=next((x for x in (1920,1280,960,500,330) if x<w),None)
    if tw: q["iiurlwidth"]=tw; p=list(wm.get(wm.API+"?"+urllib.parse.urlencode(q))["query"]["pages"].values())[0]
    ii=p["imageinfo"][0]; m=ii["extmetadata"]; u=ii.get("thumburl") or ii["url"]
    b=wm.get(u,raw=True); open(f"{d}/{n}.jpg","wb").write(b)
    D[n]={"titolo":t,"pagina":ii["descriptionurl"],"autore":cl(m,"Artist")[:90],"licenza":cl(m,"LicenseShortName"),"descr":cl(m,"ImageDescription")[:260],"data":cl(m,"DateTimeOriginal")[:60]}
    json.dump(D,open(J,"w"),ensure_ascii=False,indent=1); print(n,len(b)//1024,"KB |",D[n]["autore"],"|",D[n]["licenza"],"|",D[n]["data"],"|",D[n]["descr"][:200])
