"""
Topic: collections.Counter
--------------------------
Counter is a dict subclass that COUNTS hashable items: {item: count}.
Missing items return 0 instead of raising KeyError.

    from collections import Counter
    c = Counter(iterable)
"""

from collections import Counter

# 1. Counting characters and words
print(Counter("banana"))                # Counter({'a': 3, 'n': 2, 'b': 1})

words = "the cat and the dog and the bird".split()
wc = Counter(words)
print(wc)                               # Counter({'the': 3, 'and': 2, 'cat': 1, 'dog': 1, 'bird': 1})

# 2. Access like a dict; missing key gives 0
print(wc["the"], wc["fish"])            # 3 0

# 3. most_common(n)
print(wc.most_common(2))                # [('the', 3), ('and', 2)]

# 4. Update and subtract counts
wc.update(["cat", "cat"])
print(wc["cat"])                        # 3
wc.subtract(["the"])
print(wc["the"])                        # 2

# 5. total() and elements()
c = Counter(a=2, b=1)
print(c.total())                        # 3
print(list(c.elements()))               # ['a', 'a', 'b']

# 6. Counter arithmetic
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2)
print(c1 + c2)                          # Counter({'a': 4, 'b': 3})
print(c1 - c2)                          # Counter({'a': 2})   (negatives dropped)
print(c1 & c2)                          # Counter({'a': 1, 'b': 1})  (min)
print(c1 | c2)                          # Counter({'a': 3, 'b': 2})  (max)

# 7. Practical: class label distribution in an ML dataset
labels = ["spam", "ham", "ham", "spam", "ham", "ham"]
dist = Counter(labels)
for label, count in dist.items():
    print(f"{label}: {count} ({count / len(labels):.0%})")
# spam: 2 (33%)
# ham: 4 (67%)

# 8. Anagram check
print(Counter("listen") == Counter("silent"))   # True
