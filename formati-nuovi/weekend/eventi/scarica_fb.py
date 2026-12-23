"""Pagine pubbliche degli eventi Facebook (senza accesso) con Crawl4AI: descrizione, luogo, coordinate, indirizzo, organizzatore, prezzo. Una alla volta, con pausa. Se compare il muro di accesso si ferma."""
import asyncio,re,json,os,random
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
R=[r for r in json.load(open('elenco.json')) if not r['fuori']]
P=['2027-01-02','2027-01-03','2027-01-06','2027-01-09','2027-01-10','2027-01-16','2027-01-17','2027-01-01','2027-01-05','2027-01-08','2027-01-15','2027-01-23','2027-01-24','2027-01-30','2027-01-31','2027-01-22','2027-01-29']
R.sort(key=lambda r:(min([i for i,g in enumerate(P) if r['dal']<=g<=r['al']] or [99]),-r['interessati']))
D=json.load(open('dettagli.json')) if os.path.exists('dettagli.json') else {}
u=lambda s:json.loads('"'+s+'"') if s else ''
def uno(p,h,n=0): m=re.search(p,h); return m[1] if m else ''
async def main():
    vuoti=0
    async with AsyncWebCrawler(config=BrowserConfig(headless=True,verbose=False,text_mode=True,light_mode=True)) as c:
        for i,r in enumerate(R):
            if r['id'] in D: continue
            try: x=await c.arun(r['url'],config=CrawlerRunConfig(verbose=False,page_timeout=45000,wait_until='domcontentloaded')); h=x.html or ''
            except Exception as e: print('errore',r['id'],str(e)[:80],flush=True); await asyncio.sleep(5); continue
            desc=uno(r'"event_description":\{"text":"((?:[^"\\]|\\.)*)"',h); loc=re.search(r'"contextual_name":"((?:[^"\\]|\\.)*)","location":\{"latitude":([\d.]+),"longitude":([\d.]+)',h) or None
            la=re.search(r'"latitude":(4[12]\.[\d]+),"longitude":(1[1-3]\.[\d]+)',h)
            if not desc and '"day_time_sentence"' not in h:
                vuoti+=1; print('vuota',r['id'],len(h),flush=True)
                if vuoti>=6: print('FERMO: sei pagine vuote di fila'); break
                await asyncio.sleep(8); continue
            vuoti=0
            D[r['id']]=dict(r,desc=u(desc)[:3000],quando=u(uno(r'"day_time_sentence":"((?:[^"\\]|\\.)*)"',h)),luogo=u(loc[1]) if loc else u(uno(r'"event_place":\{[^{}]*?"contextual_name":"((?:[^"\\]|\\.)*)"',h)),lat=float(la[1]) if la else None,lon=float(la[2]) if la else None,indirizzo=u(uno(r'"one_line_address":"((?:[^"\\]|\\.)*)"',h)),chi=u(uno(r'"event_creator":\{"__typename":"\w+","name":"((?:[^"\\]|\\.)*)"',h)),chi_url=u(uno(r'"event_hosts_that_can_view_guestlist":\[\{.*?"url":"((?:[^"\\]|\\.)*)"',h)),prezzo=u(uno(r'"price_info":"((?:[^"\\]|\\.)*)"',h)),annullato='"is_canceled":true' in h[:h.find('"is_canceled"')+30] if '"is_canceled"' in h else False,biglietti=u(uno(r'"event_buy_ticket_url":"((?:[^"\\]|\\.)*)"',h)))
            if len(D)%10==0: json.dump(D,open('dettagli.json','w'),ensure_ascii=False,indent=0); print(len(D),flush=True)
            await asyncio.sleep(1+random.random()*.8)
    json.dump(D,open('dettagli.json','w'),ensure_ascii=False,indent=0); print('fatto',len(D))
asyncio.run(main())
