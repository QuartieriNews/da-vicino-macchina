"""Dettagli degli eventi RomaToday (luogo, indirizzo, date, orari, prezzo, testo) con Crawl4AI; 1 s tra le pagine."""
import asyncio, json, re
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
E = json.load(open("rt-elenco.json"))
try: D = json.load(open("rt-dettagli.json"))
except Exception: D = {}
def pulisci(s): return re.sub(r"\[\s*([^\]]+?)\s*\]\([^)]*\)", r"\1", s).strip()
async def main():
    async with AsyncWebCrawler(config=BrowserConfig(headless=True, verbose=False)) as c:
        for u, e in E.items():
            if u in D: continue
            try:
                r = await c.arun(u, config=CrawlerRunConfig(verbose=False))
            except Exception as ex:
                print("errore", u, ex, flush=True); continue
            await asyncio.sleep(1)
            md = r.markdown.raw_markdown if hasattr(r.markdown, "raw_markdown") else str(r.markdown)
            righe = md.splitlines()
            tit = next((l[2:].strip() for l in righe if l.startswith("# ")), "")
            def campo(lab):
                for i, l in enumerate(righe):
                    if l.startswith(lab + " "): return pulisci(l[len(lab) + 1:]), i
                return "", -1
            dove, i = campo("Dove")
            ind = pulisci(righe[i + 1]) if i >= 0 and i + 1 < len(righe) and "#map" in righe[i + 1] else ""
            quando, _ = campo("Quando"); prezzo, _ = campo("Prezzo")
            j = next((k for k, l in enumerate(righe) if l.startswith("Prezzo ")), 0)
            corpo = " ".join(pulisci(l) for l in righe[j + 1:j + 40] if l.strip() and not l.startswith("[ Facebook") and not l.startswith("!"))[:2500]
            D[u] = dict(e, titolo=tit, luogo=dove, indirizzo=ind, quando=quando, prezzo=prezzo, testo=corpo)
            if len(D) % 20 == 0:
                json.dump(D, open("rt-dettagli.json", "w"), ensure_ascii=False, indent=1); print(len(D), flush=True)
    json.dump(D, open("rt-dettagli.json", "w"), ensure_ascii=False, indent=1); print("fatto", len(D), flush=True)
asyncio.run(main())
