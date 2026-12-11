"""
Topic: multiprocessing Basics
-----------------------------
Each Process is a separate Python interpreter with its OWN memory and its OWN GIL,
so CPU-bound work truly runs in parallel on multiple cores.

    p = multiprocessing.Process(target=func, args=(x,))
    p.start(); p.join()

    with multiprocessing.Pool() as pool:
        results = pool.map(func, items)      # split items across worker processes

Rules:
- Put the code that starts processes inside  if __name__ == "__main__":
  (on Windows each child re-imports this file; without the guard it would spawn forever).
- Functions and data sent to processes must be picklable (top-level functions, not lambdas).
- Processes do NOT share variables; use return values, Queue, or Pool results.
- Starting a process is expensive (worst on Windows: each one starts a fresh Python).
  Use processes only when each task is big enough; for tiny tasks it can be SLOWER.
Timings are approximate and vary per machine.
"""

import multiprocessing as mp
import os
import time


def heavy(n):
    """CPU-bound: sum of squares in pure Python."""
    return sum(i * i for i in range(n))


def show_pid(label):
    print(f"  {label} running in process {os.getpid()}")


def producer(queue):
    for item in ["data1", "data2", "data3"]:
        queue.put(item)
    queue.put(None)                         # signal: no more data


counter = 0


def increment():
    global counter
    counter += 1
    print("  child sees counter =", counter)


if __name__ == "__main__":
    print("CPU cores:", mp.cpu_count())     # CPU cores: e.g. 12
    jobs = [5_000_000] * 4

    # 1. Sequential
    start = time.perf_counter()
    results = [heavy(n) for n in jobs]
    print(f"Sequential: {time.perf_counter() - start:.2f}s")       # e.g. 7.1s

    # 2. Pool.map: spread the jobs over several processes
    start = time.perf_counter()
    with mp.Pool(processes=4) as pool:
        results_parallel = pool.map(heavy, jobs)
    print(f"Pool (4):   {time.perf_counter() - start:.2f}s")       # e.g. 4.6s (faster; part of the time is process start-up)
    print("Same results:", results == results_parallel)            # Same results: True

    # 3. Single Process objects, each with its own PID
    print("Main process:", os.getpid())
    procs = [mp.Process(target=show_pid, args=(f"P{i}",)) for i in range(2)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    # P0 running in process 12345
    # P1 running in process 12346   (different PIDs = different processes)

    # 4. Queue: safely pass data between processes
    q = mp.Queue()
    p = mp.Process(target=producer, args=(q,))
    p.start()
    while (item := q.get()) is not None:
        print("  consumed", item)
    p.join()
    # consumed data1
    # consumed data2
    # consumed data3

    # 5. Memory is NOT shared: the child changes its own copy
    p = mp.Process(target=increment)
    p.start()
    p.join()                                # child sees counter = 1
    print("Parent still sees counter =", counter)   # Parent still sees counter = 0
