import asyncio,re,json,urllib.parse as up
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
t=open('fonti/capodarte.md').read(); C=[]
for m in re.finditer(r'\n## \[([^\]]+)\]\((https?://[^)]+)\)(.*?)(?=\n## |\Z)',t,re.S):
    b=m.group(3); d=re.search(r'dates=(\d{8}T\d{6})%2F(\d{8}T\d{6})',b); mu=re.search(r'Municipio [IVX]+',b); C.append(dict(t=m.group(1),u=m.group(2),da=d and d.group(1)[9:13],a=d and d.group(2)[9:13],m=mu and mu.group(0)[10:],b=re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|[*\[\]_]','',b))[-200:]))
json.dump(C,open('fonti/capodarte-elenco.json','w'),ensure_ascii=False,indent=0); print(len(C))
K=r"PRIMO APPLAUSO|MAGIA DEL|BRUTTAR|PIAZZA DI TUTTI|ENSEMBLE AURA|PIAZZA DEI SORR|A SANTA MARIA DELLA PIET|^RIDERE|TRE LINGUAGGI|DINUOVO|NATALE DA FAVOLA|MUNICIPIO IN SCENA|EFFIMERO|TRA MUSICA E|ACCOLLO|AUGUSTEO|VIOLE"
async def main():
    O=[]
    async with AsyncWebCrawler(config=BrowserConfig(headless=True,verbose=False)) as c:
        for e in C:
            if not re.search(K,e['t'].upper()): continue
            r=await c.arun(e['u'],config=CrawlerRunConfig(verbose=False)); x=re.sub(r'\]\([^)]*\)|!\[|[*_#\[]','',r.markdown.raw_markdown); i=x.upper().find(e['t'].upper()[:12]); j=x.find('01.01.2027'); e['x']=re.sub(r'\s+',' ',x[max(i,0):max(i,0)+2500]); O.append(e); print('##',e['m'],e['t'][:60],e['da'],e['a'],'\n  ',e['x'][:650]); await asyncio.sleep(.8)
    json.dump(O,open('fonti/capodarte-scelti.json','w'),ensure_ascii=False,indent=0)
asyncio.run(main())
