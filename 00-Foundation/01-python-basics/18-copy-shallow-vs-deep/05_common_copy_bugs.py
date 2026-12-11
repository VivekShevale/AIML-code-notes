"""
Topic: Common Copy Bugs (and Fixes)
-----------------------------------
| # | Bug                                   | Fix                                         |
|---|---------------------------------------|---------------------------------------------|
| 1 | def f(x=[]) mutable default argument  | default None, create the list inside        |
| 2 | grid = [[0] * 3] * 3                  | [[0] * 3 for _ in range(3)]                 |
| 3 | changing a shared config dict         | copy.deepcopy(config) before changing       |
| 4 | reusing one list inside a loop        | create a new list each iteration / .copy()  |
| 5 | function changes the caller's list    | work on a copy, or return a new list        |
"""

import copy


# ---------- Bug 1: mutable default argument ----------
def add_tag_bad(tag, tags=[]):          # the SAME list is reused on every call
    tags.append(tag)
    return tags


print(add_tag_bad("ai"))                # ['ai']
print(add_tag_bad("ml"))                # ['ai', 'ml']   (surprise: remembers the old call!)


def add_tag(tag, tags=None):            # fix: None as default, new list each call
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(add_tag("ai"), add_tag("ml"))     # ['ai'] ['ml']


# ---------- Bug 2: [[0] * 3] * 3 creates 3 references to ONE row ----------
grid_bad = [[0] * 3] * 3
grid_bad[0][0] = 1
print(grid_bad)                         # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]   (all rows changed)
print(grid_bad[0] is grid_bad[1])       # True

grid = [[0] * 3 for _ in range(3)]      # fix: a new row per iteration
grid[0][0] = 1
print(grid)                             # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]


# ---------- Bug 3: changing a shared config ----------
DEFAULT_CONFIG = {"model": "claude-haiku-5-5", "params": {"temperature": 0.7}}


def make_config_bad(temp):
    cfg = DEFAULT_CONFIG.copy()         # shallow: "params" dict is still shared
    cfg["params"]["temperature"] = temp
    return cfg


make_config_bad(0.0)
print(DEFAULT_CONFIG["params"])         # {'temperature': 0.0}   (default got corrupted)

DEFAULT_CONFIG["params"]["temperature"] = 0.7     # reset for the fixed version


def make_config(temp):
    cfg = copy.deepcopy(DEFAULT_CONFIG) # fix: deep copy before changing nested values
    cfg["params"]["temperature"] = temp
    return cfg


c1, c2 = make_config(0.0), make_config(1.0)
print(DEFAULT_CONFIG["params"], c1["params"], c2["params"])
# {'temperature': 0.7} {'temperature': 0.0} {'temperature': 1.0}


# ---------- Bug 4: reusing one list inside a loop ----------
rows_bad = []
row = []
for i in range(3):
    row.clear()
    row.extend([i, i * 10])
    rows_bad.append(row)                # appends the SAME list object 3 times
print(rows_bad)                         # [[2, 20], [2, 20], [2, 20]]

rows = []
for i in range(3):
    row = [i, i * 10]                   # fix: a new list each iteration
    rows.append(row)                    # (or rows.append(row.copy()))
print(rows)                             # [[0, 0], [1, 10], [2, 20]]


# ---------- Bug 5: a function that changes the caller's list ----------
def normalize_bad(scores):
    for i in range(len(scores)):
        scores[i] = scores[i] / 100     # changes the caller's data
    return scores


marks = [80, 90]
normalize_bad(marks)
print(marks)                            # [0.8, 0.9]   (original marks lost)


def normalize(scores):
    return [s / 100 for s in scores]    # fix: return a NEW list


marks = [80, 90]
print(normalize(marks), marks)          # [0.8, 0.9] [80, 90]
