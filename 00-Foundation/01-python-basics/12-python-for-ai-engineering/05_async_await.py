"""
Topic: async / await (asyncio)
------------------------------
Async lets ONE thread work on many I/O tasks at once: while one task waits
(network, disk, LLM response), the event loop runs another.

    async def fetch():         # coroutine function
        await asyncio.sleep(1) # pause here, let other tasks run
        return "data"

    asyncio.run(main())        # start the event loop (once, at the entry point)

- `await` can only be used inside `async def`.
- Calling fetch() does NOT run it; it returns a coroutine. You must await it.
- asyncio.gather(*coros) runs coroutines concurrently and returns results in order.
- Use asyncio.sleep, never time.sleep, inside async code (time.sleep blocks everything).
- Good for I/O-bound work (API calls); NOT for CPU-heavy work (use multiprocessing).
"""

import asyncio
import time


# 1. A coroutine that simulates an API/LLM call
async def call_api(name, delay):
    print(f"  start {name}")
    await asyncio.sleep(delay)          # non-blocking wait (pretend network)
    print(f"  done  {name}")
    return f"{name} result"


# 2. Sequential: each await waits for the previous one -> total = sum of delays
async def sequential():
    start = time.perf_counter()
    r1 = await call_api("A", 1)
    r2 = await call_api("B", 1)
    r3 = await call_api("C", 1)
    print(f"Sequential: {[r1, r2, r3]} in {time.perf_counter() - start:.1f}s")   # ~3.0s


# 3. Concurrent with gather -> total = longest delay
async def concurrent():
    start = time.perf_counter()
    results = await asyncio.gather(
        call_api("A", 1),
        call_api("B", 1),
        call_api("C", 1),
    )
    print(f"Concurrent: {results} in {time.perf_counter() - start:.1f}s")        # ~1.0s


# 4. Tasks: start now, await later
async def with_tasks():
    task = asyncio.create_task(call_api("background", 0.5))
    print("  doing other work while task runs...")
    result = await task
    print("Task:", result)


# 5. Timeout and error handling
async def with_timeout():
    try:
        await asyncio.wait_for(call_api("slow", 5), timeout=0.5)
    except asyncio.TimeoutError:
        print("Timed out after 0.5s")

    results = await asyncio.gather(
        call_api("ok", 0.1),
        failing(),
        return_exceptions=True,          # one failure doesn't cancel the rest
    )
    print("Results:", results)           # ['ok result', ValueError('boom')]


async def failing():
    await asyncio.sleep(0.1)
    raise ValueError("boom")


async def main():
    print("--- Sequential ---")
    await sequential()
    print("--- Concurrent ---")
    await concurrent()
    print("--- Tasks ---")
    await with_tasks()
    print("--- Timeout / errors ---")
    await with_timeout()


if __name__ == "__main__":
    asyncio.run(main())

# Real use: concurrent HTTP calls with httpx
#   async with httpx.AsyncClient(timeout=10) as client:
#       responses = await asyncio.gather(*(client.get(url) for url in urls))
# FastAPI endpoints and most LLM SDKs (AsyncAnthropic, AsyncOpenAI) are async too.
