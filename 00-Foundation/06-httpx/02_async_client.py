"""
Topic: httpx AsyncClient
------------------------
With async/await, while one request waits for the network, others can run.
5 requests that each take 1 second:
    sequential : ~5 s   (one after another)
    concurrent : ~1 s   (all waiting at the same time)

    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(url)                                # one call
        results = await asyncio.gather(*(client.get(u) for u in urls))   # many at once

Limit concurrency with asyncio.Semaphore so you don't flood an API (rate limits!).
Endpoint https://httpbin.org/delay/1 waits 1 second before answering.
Timings vary with your connection.
"""

import asyncio
import sys
import time

import httpx

DELAY_URL = "https://httpbin.org/delay/1"


async def fetch(client: httpx.AsyncClient, i: int) -> int:
    r = await client.get(DELAY_URL, params={"req": i})
    return r.status_code


async def sequential(n: int):
    async with httpx.AsyncClient(timeout=20) as client:
        start = time.perf_counter()
        results = [await fetch(client, i) for i in range(n)]       # await each one in turn
        print(f"Sequential: {results} in {time.perf_counter() - start:.1f}s")
        # e.g. Sequential: [200, 200, 200, 200, 200] in 5.6s


async def concurrent(n: int):
    async with httpx.AsyncClient(timeout=20) as client:
        start = time.perf_counter()
        results = await asyncio.gather(*(fetch(client, i) for i in range(n)))
        print(f"Concurrent: {results} in {time.perf_counter() - start:.1f}s")
        # e.g. Concurrent: [200, 200, 200, 200, 200] in 1.3s


async def limited(n: int, max_at_once: int):
    sem = asyncio.Semaphore(max_at_once)

    async def guarded(client, i):
        async with sem:                     # at most `max_at_once` requests in flight
            return await fetch(client, i)

    async with httpx.AsyncClient(timeout=20) as client:
        start = time.perf_counter()
        results = await asyncio.gather(*(guarded(client, i) for i in range(n)))
        print(f"Limited ({max_at_once} at once): {len(results)} done in {time.perf_counter() - start:.1f}s")
        # e.g. Limited (2 at once): 6 done in 3.5s   (3 rounds of 2)


async def errors_with_gather():
    # return_exceptions=True: one failure doesn't cancel the others
    urls = ["https://httpbin.org/status/200", "https://httpbin.org/status/500",
            "https://this-domain-does-not-exist.invalid/"]
    async with httpx.AsyncClient(timeout=10) as client:
        results = await asyncio.gather(*(client.get(u) for u in urls), return_exceptions=True)
    for url, res in zip(urls, results):
        outcome = res.status_code if isinstance(res, httpx.Response) else type(res).__name__
        print(f"  {url.split('//')[1][:32]:32} -> {outcome}")
    # httpbin.org/status/200           -> 200
    # httpbin.org/status/500           -> 500
    # this-domain-does-not-exist.inval -> ConnectError


async def main():
    await sequential(5)
    await concurrent(5)
    await limited(6, max_at_once=2)
    await errors_with_gather()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (httpx.ConnectError, httpx.TimeoutException) as e:
        sys.exit(f"Network problem ({type(e).__name__}). Check your internet connection and try again.")
    except httpx.HTTPError as e:
        sys.exit(f"HTTP error: {e}")
