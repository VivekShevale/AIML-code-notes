"""
Topic: enumerate() and zip() in Loops
-------------------------------------
enumerate(iterable, start=0) -> gives (index, item) pairs
zip(iter1, iter2, ...)       -> gives tuples of items taken from each iterable in parallel
                                (stops at the SHORTEST iterable)

Both are cleaner than writing: for i in range(len(lst)).
"""

fruits = ["apple", "mango", "kiwi"]

# 1. enumerate(): index + value
for i, fruit in enumerate(fruits):
    print(i, fruit)
# 0 apple
# 1 mango
# 2 kiwi

# 2. enumerate() with a custom start
for rank, fruit in enumerate(fruits, start=1):
    print(f"{rank}. {fruit}")
# 1. apple
# 2. mango
# 3. kiwi

# 3. enumerate() on a string: find positions of a character
for idx, ch in enumerate("banana"):
    if ch == "a":
        print("'a' at index", idx)      # 1, 3, 5

# 4. zip(): loop over two lists together
names = ["Amit", "Riya", "Karan"]
marks = [78, 92, 65]
for name, mark in zip(names, marks):
    print(f"{name}: {mark}")
# Amit: 78
# Riya: 92
# Karan: 65

# 5. zip() with three lists
cities = ["Pune", "Delhi", "Surat"]
for n, m, c in zip(names, marks, cities):
    print(n, m, c)

# 6. zip() stops at the shortest list
print(list(zip([1, 2, 3], ["a", "b"])))     # [(1, 'a'), (2, 'b')]

# 7. enumerate() + zip() together
for i, (name, mark) in enumerate(zip(names, marks), start=1):
    print(i, name, mark)
# 1 Amit 78
# 2 Riya 92
# 3 Karan 65

# 8. Unzip with zip(*pairs)
pairs = [("a", 1), ("b", 2), ("c", 3)]
letters, numbers = zip(*pairs)
print(letters, numbers)                 # ('a', 'b', 'c') (1, 2, 3)

# 9. Build a dict from two lists
print(dict(zip(names, marks)))          # {'Amit': 78, 'Riya': 92, 'Karan': 65}
