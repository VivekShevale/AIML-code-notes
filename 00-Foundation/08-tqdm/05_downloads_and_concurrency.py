"""
Topic: Download Progress and Parallel Work
------------------------------------------
1. Downloads: stream the response with requests and update the bar by bytes received.

    with requests.get(url, stream=True, timeout=10) as r:
        total = int(r.headers.get("content-length", 0))
        with tqdm(total=total, unit="B", unit_scale=True, unit_divisor=1024) as bar:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk); bar.update(len(chunk))

2. Parallel work with a bar (from tqdm.contrib.concurrent):
    thread_map(func, items, max_workers=8)     # threads: I/O-bound work
    process_map(func, items, max_workers=4)    # processes: CPU-bound work (needs __main__ guard)

Files are saved to a downloads/ folder next to this script (ignored by git).
Bars go to stderr; times in the sample bars vary per run ("e.g.").
"""

import sys
import time
from pathlib import Path

from tqdm import tqdm
from tqdm.contrib.concurrent import process_map, thread_map

DOWNLOADS = Path(__file__).parent / "downloads"


def download(url: str, dest: Path) -> int:
    import requests

    with requests.get(url, stream=True, timeout=15) as r:
        r.raise_for_status()
        total = int(r.headers.get("content-length", 0))
        with open(dest, "wb") as f, tqdm(total=total, unit="B", unit_scale=True,
                                          unit_divisor=1024, desc=dest.name) as bar:
            for chunk in r.iter_content(chunk_size=4096):
                f.write(chunk)
                bar.update(len(chunk))
    return dest.stat().st_size


def fake_io_task(i: int) -> int:
    time.sleep(0.1)                     # e.g. one API call
    return i * 2


def cpu_task(n: int) -> int:
    return sum(k * k for k in range(n))


if __name__ == "__main__":
    DOWNLOADS.mkdir(exist_ok=True)

    # 1. Download with a byte progress bar
    try:
        size = download("https://httpbin.org/bytes/204800", DOWNLOADS / "sample.bin")
        print("1. saved", size, "bytes")    # 1. saved 204800 bytes
        # e.g. sample.bin: 100%|██████████| 200k/200k [00:01<00:00, 154kB/s]
    except ImportError:
        print("1. skipped: pip install requests")
    except Exception as e:              # requests' ConnectionError, Timeout, HTTPError
        print(f"1. download skipped ({type(e).__name__}): check your internet connection")

    # 2. thread_map: 20 I/O tasks with 10 threads (~0.2 s instead of 2 s)
    start = time.perf_counter()
    results = thread_map(fake_io_task, range(20), max_workers=10, desc="API calls")
    print(f"2. {len(results)} results, first {results[:3]}")   # 2. 20 results, first [0, 2, 4]
    print(f"   took {time.perf_counter() - start:.1f}s")       # e.g.    took 0.2s
    # e.g. API calls: 100%|██████████| 20/20 [00:00<00:00, 95.1it/s]

    # 3. process_map: CPU-heavy work on several cores (chunksize groups tasks per process)
    results = process_map(cpu_task, [200_000] * 8, max_workers=4, chunksize=2, desc="CPU jobs")
    print("3. all equal:", len(set(results)) == 1, results[0])   # 3. all equal: True 2666646666700000
    # e.g. CPU jobs: 100%|██████████| 8/8 [00:01<00:00,  6.10it/s]
