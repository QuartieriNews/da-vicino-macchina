#!/usr/bin/env python3
"""Client Openverse (da claude/openverse-accesso.md): solo PD, CC0, CC BY, CC BY-SA, senza Commons; una richiesta al secondo."""
import sys,os,json,time,hashlib,urllib.request,urllib.parse,urllib.error
UA="DaVicinoBot/1.0 (Quartieri News; reel di quartiere)";API="https://api.openverse.org/v1";CACHE=os.path.expanduser("~/.cache/openverse")
NOMI={"by":"CC BY","by-sa":"CC BY-SA","cc0":"CC0","pdm":"pubblico dominio"};_u=[0.0]
def http(url):
    for k in range(3):
        time.sleep(max(0,1.0-(time.time()-_u[0])));_u[0]=time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=60) as r:return r.read()
        except urllib.error.HTTPError as e:
            if e.code in(429,500,502,503,504) and k<2:time.sleep(float(e.headers.get("Retry-After") or 5*(k+1)));continue
            raise
def cerca(q,n=10):
    url=f"{API}/images/?"+urllib.parse.urlencode({"q":q,"license":"by,by-sa,cc0,pdm","page_size":n,"excluded_source":"wikimedia"});os.makedirs(CACHE,exist_ok=True);cp=f"{CACHE}/{hashlib.sha1(url.encode()).hexdigest()}.json"
    if os.path.exists(cp):return json.load(open(cp))
    d=json.loads(http(url));json.dump(d,open(cp,"w"));return d
def lic(r):return(NOMI.get(r.get("license"),"?")+(" "+(r.get("license_version") or "") if r.get("license") in("by","by-sa") else "")).strip()
def scarica(i,dest):
    r=json.loads(http(f"{API}/images/{i}/"))
    try:b=http(r["url"])
    except urllib.error.HTTPError as e:
        if e.code not in(401,403):raise
        b=http(r["thumbnail"]+"?full_size=true")
    open(dest,"wb").write(b);print(dest,len(b),"|",r.get("title"),"|",r.get("creator"),"|",lic(r),"|",r.get("foreign_landing_url"))
if __name__=="__main__":
    a=sys.argv[1:]
    if a[0]=="cerca":
        d=cerca(a[1],int(a[2]) if len(a)>2 else 10);print("##",a[1],d.get("result_count"))
        for r in d.get("results",[]):print("  ",r["id"],(r.get("title") or "")[:70],f"{r.get('width')}x{r.get('height')}",r.get("creator"),"|",lic(r))
    else:scarica(a[1],a[2])
