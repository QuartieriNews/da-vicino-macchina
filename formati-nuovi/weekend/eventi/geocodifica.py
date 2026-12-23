import json,time,urllib.request,urllib.parse,unifica as U
E=U.carica(); G=U.GEO; T=sorted({e.get('ricerca') for e in E if not e['lat'] and e.get('ricerca')}-set(G)); print(len(T))
for v in T:
    q=v if 'roma' in v.lower() else v+', Roma'
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(dict(q=q,format='json',limit=1,countrycodes='it'))
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'DaVicinoBot/1.0 (Quartieri News; Riccardo Benvenuti; info@quartierinews.it) reel di quartiere'}),timeout=20)); G[v]=[float(r[0]['lat']),float(r[0]['lon'])] if r else None
    except Exception as x: print(v,x)
    time.sleep(1.1); json.dump(G,open('geo-eventi.json','w'),ensure_ascii=False)
print(sum(1 for v in T if G.get(v)),'trovati'); print([v for v in T if not G.get(v)][:80])
