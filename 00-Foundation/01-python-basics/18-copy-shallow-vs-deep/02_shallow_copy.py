"""
Topic: Shallow Copy
-------------------
A shallow copy creates a NEW outer container, but fills it with references to the SAME
inner objects.

    original = [[1, 2], [3, 4]]
    shallow  = original.copy()

    original ─┐            ┌─> [1, 2]
              ├─ (2 lists) ┤
    shallow  ─┘            └─> [3, 4]     <- inner lists are SHARED

| Container | Shallow copy methods                                  |
|-----------|-------------------------------------------------------|
| list      | a.copy(), a[:], list(a), copy.copy(a)                 |
| dict      | d.copy(), dict(d), {**d}, copy.copy(d)                |
| set       | s.copy(), set(s)                                      |

Safe when items are immutable (numbers, strings). Risky when items are lists/dicts.
"""

import copy

# 1. All shallow-copy methods make a new outer list
a = [1, 2, 3]
copies = [a.copy(), a[:], list(a), copy.copy(a)]
print([c is a for c in copies])         # [False, False, False, False]
print([c == a for c in copies])         # [True, True, True, True]

# 2. Flat list of immutable items: shallow copy is fully safe
b = a.copy()
b[0] = 100
print(a, b)                             # [1, 2, 3] [100, 2, 3]

# 3. Nested list: inner lists are SHARED
matrix = [[1, 2], [3, 4]]
shallow = matrix.copy()
print(shallow is matrix)                # False  (new outer list)
print(shallow[0] is matrix[0])          # True   (same inner list!)

shallow[0] = [9, 9]                     # replacing an item: only affects the copy
print(matrix)                           # [[1, 2], [3, 4]]

shallow[1].append(5)                    # changing a shared inner list: affects BOTH
print(matrix)                           # [[1, 2], [3, 4, 5]]

# 4. Dict shallow copies
user = {"name": "Rajesh", "skills": ["python"]}
copies = [user.copy(), dict(user), {**user}, copy.copy(user)]
print([c is user for c in copies])      # [False, False, False, False]

u2 = user.copy()
u2["name"] = "Ramesh"                   # top-level change: independent
u2["skills"].append("ml")               # nested change: shared
print(user)                             # {'name': 'Rajesh', 'skills': ['python', 'ml']}

# 5. Set copy
tags = {"ai", "ml"}
t2 = tags.copy()
t2.add("nlp")
print(sorted(tags), sorted(t2))         # ['ai', 'ml'] ['ai', 'ml', 'nlp']

# 6. Shallow copy of a list of dicts: each dict is still shared
students = [{"name": "Suresh", "marks": 80}]
backup = students[:]
students[0]["marks"] = 95
print(backup[0]["marks"])               # 95   (backup didn't protect the data)

# 7. Fix for one level of nesting: copy the inner items too
safe = [s.copy() for s in students]
students[0]["marks"] = 50
print(safe[0]["marks"])                 # 95   (independent now)
