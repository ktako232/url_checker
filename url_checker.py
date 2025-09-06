# url_checker.py
import sys
import aiohttp
import asyncio

async def fetch(session, url):
    try:
        async with session.get(url, timeout=10) as resp:
            return url, resp.status
    except Exception as e:
        return url, f"ERROR: {type(e).__name__}"

async def main(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        results = await asyncio.gather(*tasks)
        for url, status in results:
            print(f"{url}: {status}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python url_checker.py <url1> <url2> ...")
        sys.exit(1)
    urls = sys.argv[1:]
    asyncio.run(main(urls))

