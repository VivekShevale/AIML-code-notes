"""
Topic: collections.defaultdict
------------------------------
A dict that creates a DEFAULT value automatically when a missing key is accessed.
You pass a "default factory" (a function with no arguments):

    defaultdict(int)    -> missing key gets 0
    defaultdict(list)   -> missing key gets []
    defaultdict(set)    -> missing key gets set()
    defaultdict(lambda: "N/A") -> custom default

No more "if key not in d: d[key] = []" boilerplate.
"""

from collections import defaultdict

# 1. Normal dict vs defaultdict
d = {}
# d["x"] += 1                       # KeyError: 'x'
dd = defaultdict(int)
dd["x"] += 1
print(dd["x"], dd["y"])             # 1 0   (accessing "y" created it)
print(dict(dd))                     # {'x': 1, 'y': 0}

# 2. Counting with defaultdict(int)
freq = defaultdict(int)
for ch in "hello":
    freq[ch] += 1
print(dict(freq))                   # {'h': 1, 'e': 1, 'l': 2, 'o': 1}

# 3. Grouping with defaultdict(list)
students = [("Rajesh", "AIML"), ("Ramesh", "CSE"), ("Suresh", "AIML"), ("Ram", "IT")]
by_branch = defaultdict(list)
for name, branch in students:
    by_branch[branch].append(name)
print(dict(by_branch))
# {'AIML': ['Rajesh', 'Suresh'], 'CSE': ['Ramesh'], 'IT': ['Ram']}

# Same thing with a plain dict needs setdefault
plain = {}
for name, branch in students:
    plain.setdefault(branch, []).append(name)
print(plain == dict(by_branch))     # True

# 4. Unique values with defaultdict(set)
visits = [("Rajesh", "home"), ("Rajesh", "cart"), ("Rajesh", "home"), ("Yogesh", "home")]
pages = defaultdict(set)
for user, page in visits:
    pages[user].add(page)
print({u: sorted(p) for u, p in pages.items()})   # {'Rajesh': ['cart', 'home'], 'Yogesh': ['home']}

# 5. Custom default with lambda
status = defaultdict(lambda: "unknown")
status["Ram"] = "active"
print(status["Ram"], status["Suresh"])  # active unknown

# 6. Nested defaultdict: graph adjacency list
graph = defaultdict(list)
for a, b in [("A", "B"), ("A", "C"), ("B", "C")]:
    graph[a].append(b)
    graph[b].append(a)
print(dict(graph))                  # {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['A', 'B']}
