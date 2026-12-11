"""
Topic: Built-in Functions Used with Lists
-----------------------------------------
| Function                    | Returns                                          |
|-----------------------------|--------------------------------------------------|
| len(lst)                    | number of items                                  |
| min(lst) / max(lst)         | smallest / largest item (key= supported)         |
| sum(lst, start=0)           | total of numbers                                 |
| sorted(iter, key, reverse)  | NEW sorted list (original unchanged)             |
| zip(a, b, ...)              | pairs items by position (stops at shortest)      |
| list(iterable)              | converts any iterable to a list                  |
"""

marks = [78, 92, 65, 88, 71]

# 1. len()
print(len(marks))               # 5

# 2. min() / max()
print(min(marks), max(marks))   # 65 92
words = ["kiwi", "banana", "fig"]
print(min(words))               # banana  (alphabetical)
print(max(words, key=len))      # banana  (longest)

# 3. sum()
print(sum(marks))               # 394
print(sum(marks) / len(marks))  # 78.8   (average)
print(sum([1, 2, 3], 10))       # 16     (start value 10)

# 4. sorted(): returns a new list
print(sorted(marks))                    # [65, 71, 78, 88, 92]
print(sorted(marks, reverse=True))      # [92, 88, 78, 71, 65]
print(marks)                            # [78, 92, 65, 88, 71]  (unchanged)
print(sorted(words, key=len))           # ['fig', 'kiwi', 'banana']
print(sorted("python"))                 # ['h', 'n', 'o', 'p', 't', 'y'] (works on any iterable)

# 5. zip(): combine lists element by element
names = ["Amit", "Riya", "Karan"]
scores = [85, 92, 78]
print(list(zip(names, scores)))         # [('Amit', 85), ('Riya', 92), ('Karan', 78)]
for n, s in zip(names, scores):
    print(f"{n}: {s}")
# Amit: 85
# Riya: 92
# Karan: 78
print(dict(zip(names, scores)))         # {'Amit': 85, 'Riya': 92, 'Karan': 78}
print(list(zip([1, 2, 3], ["a", "b"]))) # [(1, 'a'), (2, 'b')]  (stops at shortest)

# Unzip with *
pairs = [("a", 1), ("b", 2)]
letters, numbers = zip(*pairs)
print(letters, numbers)                 # ('a', 'b') (1, 2)

# 6. list(): convert to list
print(list("hey"))                      # ['h', 'e', 'y']
print(list((1, 2, 3)))                  # [1, 2, 3]
print(list(range(0, 10, 3)))            # [0, 3, 6, 9]
print(list({"x": 1, "y": 2}))           # ['x', 'y']  (dict keys)

# 7. Bonus: any(), all(), reversed(), enumerate()
print(any(m > 90 for m in marks))       # True   (at least one)
print(all(m > 60 for m in marks))       # True   (every one)
print(list(reversed(marks)))            # [71, 88, 65, 92, 78]
print(list(enumerate(["a", "b"])))      # [(0, 'a'), (1, 'b')]
