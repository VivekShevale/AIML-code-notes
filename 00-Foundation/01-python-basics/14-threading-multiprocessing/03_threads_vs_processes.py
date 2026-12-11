"""
Topic: Threads vs Processes with concurrent.futures
---------------------------------------------------
concurrent.futures gives ONE simple API for both:

    with ThreadPoolExecutor(max_workers=4) as ex:    # threads
        results = list(ex.map(func, items))

    with ProcessPoolExecutor(max_workers=4) as ex:   # processes
        results = list(ex.map(func, items))

    future = ex.submit(func, arg)     # schedule one call
    future.result()                   # wait for and get its result
    as_completed(futures)             # results in the order they FINISH

Experiment below:
- I/O-bound task  -> threads win (processes also work but cost more to start)
- CPU-bound task  -> processes win, threads give NO speed-up because of the GIL
Timings are approximate and vary per machine.
"""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


def io_task(n):
    time.sleep(0.5)                 # waiting (API call, file download)
    return n


def cpu_task(n):
    return sum(i * i for i in range(n))     # pure-Python computation


def timed(label, func):
    start = time.perf_counter()
    func()
    print(f"  {label:12} {time.perf_counter() - start:.2f}s")


if __name__ == "__main__":
    io_items = list(range(8))
    cpu_items = [3_000_000] * 8

    print("I/O-bound (8 tasks x 0.5s):")
    timed("sequential", lambda: [io_task(n) for n in io_items])
    with ThreadPoolExecutor(max_workers=8) as ex:
        timed("threads", lambda: list(ex.map(io_task, io_items)))
    with ProcessPoolExecutor(max_workers=8) as ex:
        timed("processes", lambda: list(ex.map(io_task, io_items)))
    # sequential   4.0s
    # threads      0.6s    <- best
    # processes    1.5s    (works, but starting processes is costly)

    print("CPU-bound (8 heavy loops):")
    timed("sequential", lambda: [cpu_task(n) for n in cpu_items])
    with ThreadPoolExecutor(max_workers=8) as ex:
        timed("threads", lambda: list(ex.map(cpu_task, cpu_items)))
    with ProcessPoolExecutor(max_workers=8) as ex:
        timed("processes", lambda: list(ex.map(cpu_task, cpu_items)))
    # sequential   10.5s
    # threads      10.2s   <- no gain (GIL)
    # processes    5.2s    <- best (gain depends on free CPU cores)

    # submit + as_completed: handle results as soon as each finishes
    def fetch(name, delay):
        time.sleep(delay)
        return f"{name} ({delay}s)"

    with ThreadPoolExecutor() as ex:
        futures = [ex.submit(fetch, n, d) for n, d in [("slow", 0.6), ("fast", 0.1), ("medium", 0.3)]]
        for f in as_completed(futures):
            print("  finished:", f.result())
    # finished: fast (0.1s)
    # finished: medium (0.3s)
    # finished: slow (0.6s)
