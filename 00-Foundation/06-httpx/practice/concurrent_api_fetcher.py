"""
Practice: Concurrent API Fetcher
--------------------------------
Problem: Build a report for users 1-10 of https://jsonplaceholder.typicode.com.
For each user fetch their profile, posts and todos (30 requests in total), then print:
- name, number of posts, todos completed / total
Requirements:
- use ONE httpx.AsyncClient and run requests concurrently
- never have more than 5 requests in flight (asyncio.Semaphore)
- one failing request must not crash the whole report
- compare the time with a sequential version
"""

import asyncio
import sys
import time

import httpx

BASE = "https://jsonplaceholder.typicode.com"
MAX_IN_FLIGHT = 5


async def get_json(client: httpx.AsyncClient, sem: asyncio.Semaphore, path: str, params=None):
    async with sem:
        r = await client.get(path, params=params)
        r.raise_for_status()
        return r.json()


async def user_summary(client, sem, user_id: int, concurrent: bool = True) -> dict:
    calls = [
        lambda: get_json(client, sem, f"/users/{user_id}"),
        lambda: get_json(client, sem, "/posts", {"userId": user_id}),
        lambda: get_json(client, sem, "/todos", {"userId": user_id}),
    ]
    if concurrent:
        user, posts, todos = await asyncio.gather(*(c() for c in calls))
    else:
        user, posts, todos = [await c() for c in calls]      # strictly one request at a time
    done = sum(t["completed"] for t in todos)
    return {"name": user["name"], "posts": len(posts), "done": done, "todos": len(todos)}


async def run(concurrent: bool) -> float:
    sem = asyncio.Semaphore(MAX_IN_FLIGHT)
    start = time.perf_counter()
    async with httpx.AsyncClient(base_url=BASE, timeout=15) as client:
        if concurrent:
            results = await asyncio.gather(*(user_summary(client, sem, u) for u in range(1, 11)),
                                           return_exceptions=True)
        else:
            results = []
            for u in range(1, 11):
                try:
                    results.append(await user_summary(client, sem, u, concurrent=False))
                except httpx.HTTPError as e:
                    results.append(e)
    elapsed = time.perf_counter() - start
    if concurrent:
        print(f"{'User':25} {'Posts':>5} {'Todos done':>11}")
        for res in results:
            if isinstance(res, Exception):
                print(f"{'(failed)':25} {type(res).__name__}")
            else:
                print(f"{res['name']:25} {res['posts']:>5} {res['done']:>5}/{res['todos']}")
    return elapsed


async def main():
    t_conc = await run(concurrent=True)
    t_seq = await run(concurrent=False)
    print(f"\nConcurrent: {t_conc:.2f}s   Sequential: {t_seq:.2f}s   Speed-up: {t_seq / t_conc:.1f}x")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (httpx.ConnectError, httpx.TimeoutException) as e:
        sys.exit(f"Network problem ({type(e).__name__}). Check your internet connection and try again.")

# User                      Posts  Todos done
# Leanne Graham                10    11/20
# Ervin Howell                 10     8/20
# Clementine Bauch             10     7/20
# Patricia Lebsack             10     6/20
# Chelsey Dietrich             10    12/20
# Mrs. Dennis Schulist         10     6/20
# Kurtis Weissnat              10     9/20
# Nicholas Runolfsdottir V     10    11/20
# Glenna Reichert              10     8/20
# Clementina DuBuque           10    12/20
#
# e.g. Concurrent: 1.20s   Sequential: 4.80s   Speed-up: 4.0x
