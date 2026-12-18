"""Eventi RomaToday per i due fine settimana, con Crawl4AI (prima scelta del progetto per lo scraping). Pausa di 1 s tra le pagine."""
import asyncio, json, re, sys
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
UA = "Mozilla/5.0 DaVicinoBot/1.0 (Quartieri News; info@quartierinews.it)"
async def main():
    out = {}
    async with AsyncWebCrawler(config=BrowserConfig(headless=True, user_agent=UA, verbose=False)) as c:
        for dal, al in [("2026-12-05", "2026-12-06"), ("2026-12-12", "2026-12-13")]:
            prec = None
            for p in range(1, 30):
                url = f"https://www.romatoday.it/eventi/dal/{dal}/al/{al}/" + (f"pag/{p}/" if p > 1 else "")
                r = await c.arun(url, config=CrawlerRunConfig(verbose=False))
                await asyncio.sleep(1)
                links = {l["href"] for l in (r.links or {}).get("internal", []) if re.search(r"romatoday\.it/eventi/[a-z0-9-]+\.html$", l["href"])}
                if p > 1 and links == prec: break
                prec = links
                for l in links: out.setdefault(l, {"url": l, "weekend": []})
                for l in links:
                    if dal not in out[l]["weekend"]: out[l]["weekend"].append(dal)
                print(dal, p, len(links), flush=True)
    json.dump(out, open("rt-elenco.json", "w"), ensure_ascii=False, indent=1)
asyncio.run(main())
