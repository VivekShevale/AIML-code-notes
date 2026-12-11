"""
Topic: Deep Copy
----------------
copy.deepcopy(obj) recursively copies the object AND everything inside it.
The result shares nothing mutable with the original.

    original ──> [ [1, 2], [3, 4] ]
    deep     ──> [ [1, 2], [3, 4] ]     <- brand-new inner lists too

- Use it for nested structures you want to change independently (configs, game states,
  ML experiment settings, a "before" snapshot).
- Cost: slower and uses more memory than a shallow copy (it walks the whole structure).
- It handles self-references and repeated objects using an internal "memo" dict, so it
  never loops forever and keeps shared structure inside the copy.
Timings are approximate and vary per machine.
"""

import copy
import time

# 1. Deep copy: nested items are independent
matrix = [[1, 2], [3, 4]]
deep = copy.deepcopy(matrix)
print(deep[0] is matrix[0])             # False
deep[1].append(5)
print(matrix, deep)                     # [[1, 2], [3, 4]] [[1, 2], [3, 4, 5]]

# 2. Deep copy of a nested config
base_config = {
    "model": {"name": "claude-sonnet-5-5", "params": {"temperature": 0.7, "stop": ["\n\n"]}},
    "retries": 3,
}
experiment = copy.deepcopy(base_config)
experiment["model"]["params"]["temperature"] = 0.0
experiment["model"]["params"]["stop"].append("END")
print(base_config["model"]["params"])   # {'temperature': 0.7, 'stop': ['\n\n']}   (untouched)
print(experiment["model"]["params"])    # {'temperature': 0.0, 'stop': ['\n\n', 'END']}

# 3. Shallow vs deep side by side
data = {"scores": [80, 90]}
shallow = copy.copy(data)
deep = copy.deepcopy(data)
data["scores"].append(100)
print(shallow["scores"], deep["scores"])    # [80, 90, 100] [80, 90]

# 4. Immutable items are not duplicated (no need: they can't change)
t = ("ram", 21)
print(copy.deepcopy(t) is t)            # True   (tuple of immutables is returned as-is)
s = "suresh"
print(copy.deepcopy(s) is s)            # True

# 5. Shared references INSIDE the object are preserved in the copy
shared = [0]
pair = [shared, shared]                 # both items are the same list
pair_copy = copy.deepcopy(pair)
print(pair_copy[0] is pair_copy[1])     # True   (still shared with each other...)
print(pair_copy[0] is shared)           # False  (...but not with the original)

# 6. Self-referencing objects don't cause infinite loops
node = {"name": "root"}
node["self"] = node                     # points to itself
node_copy = copy.deepcopy(node)
print(node_copy["self"] is node_copy)   # True
print(node_copy is node)                # False

# 7. Cost: deep copy is much slower for big nested data
big = [[i, i + 1, [i * 2]] for i in range(100_000)]

start = time.perf_counter()
copy.copy(big)
print(f"shallow: {time.perf_counter() - start:.4f}s")   # e.g. shallow: 0.0030s

start = time.perf_counter()
copy.deepcopy(big)
print(f"deep:    {time.perf_counter() - start:.4f}s")   # e.g. deep:    0.4500s

# Rule: shallow copy when items are immutable or you only replace top-level items;
#       deep copy when you will change nested items.
