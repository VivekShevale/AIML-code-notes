"""
Topic: Basic Progress Bars
--------------------------
Wrap any iterable in tqdm() and it shows a live progress bar while the loop runs.

    from tqdm import tqdm, trange
    for x in tqdm(items, desc="Working"): ...
    for i in trange(100): ...                    # same as tqdm(range(100))

| Option          | Effect                                                  |
|-----------------|---------------------------------------------------------|
| desc            | label shown before the bar                              |
| total           | number of steps, needed for generators (no len())       |
| unit            | name of one step ("it" by default)                      |
| unit_scale      | 1500 -> 1.50k                                           |
| leave           | keep (True, default) or remove (False) the bar at the end |
| disable         | turn the bar off completely                             |

Bars go to stderr; speed and times in the sample bars below vary per run ("e.g.").
"""

import time

from tqdm import tqdm, trange

# 1. Wrap a list
files = [f"doc_{i}.txt" for i in range(20)]
processed = []
for name in tqdm(files):
    time.sleep(0.02)
    processed.append(name.upper())
print("1. processed:", len(processed))      # 1. processed: 20
# e.g. 100%|██████████| 20/20 [00:00<00:00, 48.7it/s]

# 2. trange and desc
total = 0
for i in trange(30, desc="Summing"):
    time.sleep(0.01)
    total += i
print("2. total:", total)                   # 2. total: 435
# e.g. Summing: 100%|██████████| 30/30 [00:00<00:00, 63.1it/s]

# 3. Generators have no len(): pass total=
def read_rows(n):
    for i in range(n):
        yield {"id": i}


rows = list(tqdm(read_rows(25), total=25, desc="Reading", unit="row"))
print("3. rows:", len(rows))                # 3. rows: 25
# e.g. Reading: 100%|██████████| 25/25 [00:00<00:00, 25000.0row/s]

# 4. unit_scale: large counts shown as k / M
count = sum(1 for _ in tqdm(range(1_500_000), desc="Tokens", unit="tok", unit_scale=True))
print("4. count:", count)                   # 4. count: 1500000
# e.g. Tokens: 100%|██████████| 1.50M/1.50M [00:00<00:00, 5.42Mtok/s]

# 5. leave=False: the bar disappears when done (good for inner/temporary loops)
for _ in tqdm(range(10), desc="Temporary", leave=False):
    time.sleep(0.02)
print("5. temporary bar removed")           # 5. temporary bar removed

# 6. disable: switch bars off (e.g. in production or when output goes to a log file)
VERBOSE = False
squares = [x * x for x in tqdm(range(5), disable=not VERBOSE)]
print("6. squares:", squares)               # 6. squares: [0, 1, 4, 9, 16]

# 7. Works with enumerate / zip: put tqdm on the OUTSIDE and give total
names = ["Rajesh", "Ramesh", "Ram", "Suresh", "Yogesh"]
scores = [88, 72, 95, 64, 81]
for i, (name, score) in tqdm(enumerate(zip(names, scores)), total=len(names), desc="Grading"):
    time.sleep(0.05)
print("7. graded", len(names), "students")  # 7. graded 5 students
