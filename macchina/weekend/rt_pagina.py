import asyncio, json, sys
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
async def main(url):
    async with AsyncWebCrawler(config=BrowserConfig(headless=True, verbose=False)) as c:
        r = await c.arun(url, config=CrawlerRunConfig(verbose=False))
        print(r.markdown.raw_markdown[:6000] if hasattr(r.markdown,'raw_markdown') else str(r.markdown)[:6000])
asyncio.run(main(sys.argv[1]))
