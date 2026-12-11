"""
Topic: threading Basics
-----------------------
A thread is a lightweight unit of execution INSIDE one process. All threads share memory.
Because of the GIL, threads speed up I/O-bound work (waiting) but not CPU-bound work.

    t = threading.Thread(target=func, args=(a, b))
    t.start()     # begin running func in the background
    t.join()      # wait for it to finish

time.sleep() below stands in for real waiting (an API call, a download).
Timings are approximate and vary per machine.
"""

import threading
import time


def download(file_name, seconds):
    print(f"  start {file_name}")
    time.sleep(seconds)                     # simulates network waiting
    print(f"  done  {file_name}")


files = [("a.csv", 1), ("b.csv", 1), ("c.csv", 1)]

# 1. Sequential: one after another
start = time.perf_counter()
for name, sec in files:
    download(name, sec)
print(f"Sequential: {time.perf_counter() - start:.1f}s")     # Sequential: 3.0s

# 2. Threads: all wait at the same time
start = time.perf_counter()
threads = [threading.Thread(target=download, args=(name, sec)) for name, sec in files]
for t in threads:
    t.start()
for t in threads:
    t.join()                                # wait for all threads
print(f"Threaded:   {time.perf_counter() - start:.1f}s")     # Threaded:   1.0s

# 3. Thread info
def worker():
    print("  running in:", threading.current_thread().name)


t = threading.Thread(target=worker, name="Worker-1")
t.start()
t.join()                                    # running in: Worker-1
print("Main thread:", threading.current_thread().name)       # Main thread: MainThread

# 4. Daemon thread: killed automatically when the main program exits
#    (use for background helpers like heartbeats; never for saving data)
bg = threading.Thread(target=time.sleep, args=(100,), daemon=True)
bg.start()
print("Daemon alive:", bg.is_alive())       # Daemon alive: True  (program won't wait for it)

# 5. Race condition: threads change shared data at the same time
counter = 0


def add_unsafe(n):
    global counter
    for _ in range(n):
        value = counter                     # read
        time.sleep(0)                       # give other threads a chance to run (makes the bug visible)
        counter = value + 1                 # write: may overwrite another thread's update


threads = [threading.Thread(target=add_unsafe, args=(1000,)) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Without lock:", counter, "(expected 4000)")   # Without lock: e.g. 1012 (expected 4000)

# 6. Fix with a Lock: only one thread at a time enters the "with lock" block
counter = 0
lock = threading.Lock()


def add_safe(n):
    global counter
    for _ in range(n):
        with lock:
            value = counter
            time.sleep(0)
            counter = value + 1


threads = [threading.Thread(target=add_safe, args=(1000,)) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("With lock:   ", counter)             # With lock:    4000
