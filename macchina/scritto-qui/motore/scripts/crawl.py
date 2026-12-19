"""Crawl4AI helper: fetch pages politely (robots.txt respected) and save clean text.
  python3 crawl.py <outdir> <url> [<url> ...]   -> one .md per page, prints a short excerpt"""
import asyncio, hashlib, os, re, sys
os.environ["CRAWL4AI_NO_CLOUD_NOTICE"] = "1"
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode

def clean(md):
    out = []
    for ln in md.splitlines():
        s = ln.strip()
        if not s: continue
        if re.match(r"^(\* )?\[!?\[?[^\]]*\]\([^)]*\)\s*$", s): continue          # a line that is only a link/image
        s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
        if len(s) < 3: continue
        out.append(s)
    return "\n".join(out)

async def main(outdir, urls):
    os.makedirs(outdir, exist_ok=True)
    cfg = CrawlerRunConfig(cache_mode=CacheMode.BYPASS, check_robots_txt=True, page_timeout=45000, verbose=False)
    async with AsyncWebCrawler(config=BrowserConfig(headless=True, verbose=False)) as c:
        for u in urls:
            try:
                r = await c.arun(url=u, config=cfg)
            except Exception as e:
                print("##", u, "ERRORE", str(e)[:120]); continue
            if not r.success:
                print("##", u, "NON LETTA", r.status_code, (r.error_message or "")[:120]); continue
            txt = clean(str(r.markdown or ""))
            p = f"{outdir}/{hashlib.md5(u.encode()).hexdigest()[:8]}.md"
            open(p, "w").write(u + "\n\n" + txt)
            print("##", u, "->", p, len(txt), "caratteri")
            await asyncio.sleep(1.5)

asyncio.run(main(sys.argv[1], sys.argv[2:]))
