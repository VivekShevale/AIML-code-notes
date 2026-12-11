"""
Topic: functools.cached_property
--------------------------------
@cached_property turns a method into an attribute that is computed ONCE (on first access)
and then stored on the instance. Later accesses read the stored value.

| Decorator          | Runs the method              | Can reset?          |
|--------------------|------------------------------|---------------------|
| @property          | on EVERY access              | nothing to reset    |
| @cached_property   | on FIRST access only         | yes: del obj.attr   |

Use it for expensive values that don't change while the object lives:
loading a file, building an index, computing statistics.
If the underlying data changes, delete the cached attribute so it recomputes.
"""

import statistics
from functools import cached_property


class Dataset:
    def __init__(self, values):
        self.values = values

    @property
    def mean_property(self):
        print("  computing mean (property)")
        return statistics.mean(self.values)

    @cached_property
    def stdev(self):
        print("  computing stdev (cached_property)")
        return round(statistics.stdev(self.values), 2)


ds = Dataset([72, 85, 90, 66, 85])

# 1. property: recomputed every time
print(ds.mean_property)
#   computing mean (property)
# 79.6
print(ds.mean_property)
#   computing mean (property)
# 79.6

# 2. cached_property: computed once
print(ds.stdev)
#   computing stdev (cached_property)
# 10.11
print(ds.stdev)                         # 10.11  (no "computing" line: value reused)

# 3. Where is it stored? In the instance __dict__
print("stdev" in ds.__dict__)           # True
print(ds.__dict__["stdev"])             # 10.11

# 4. Stale value problem: data changed but the cached value didn't
ds.values.append(20)
print(ds.stdev)                         # 10.11  (stale!)

# 5. Invalidate with del, next access recomputes
del ds.stdev
print(ds.stdev)
#   computing stdev (cached_property)
# 25.96


# 6. Practical: expensive setup done lazily (only if used)
class Document:
    def __init__(self, text):
        self.text = text

    @cached_property
    def words(self):
        print("  tokenizing...")
        return self.text.lower().split()

    @cached_property
    def vocabulary(self):
        return sorted(set(self.words))      # reuses the cached words


doc = Document("Ram met Suresh and Ram met Yogesh")
print(len(doc.words))
#   tokenizing...
# 7
print(doc.vocabulary)                   # ['and', 'met', 'ram', 'suresh', 'yogesh']   (no second tokenizing)

# 7. Unlike @property, a cached_property can be overwritten
doc.words = ["custom"]
print(doc.words)                        # ['custom']
