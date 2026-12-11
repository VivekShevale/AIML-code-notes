"""
Topic: lambda, map, filter, sorted(key=...)
-------------------------------------------
lambda : a small anonymous (unnamed) function written in one line.
         Syntax: lambda arguments: expression     (the expression's value is returned)

map(func, iterable)       : apply func to EVERY item          -> map object (wrap in list())
filter(func, iterable)    : keep items where func is True     -> filter object
sorted(iterable, key=func, reverse=False) : sort using func(item) as the comparison value
"""

from functools import reduce

# 1. lambda basics
square = lambda x: x * x                # same as: def square(x): return x * x
add = lambda a, b: a + b
print(square(5), add(2, 3))             # 25 5

check = lambda n: "Even" if n % 2 == 0 else "Odd"
print(check(7))                         # Odd

# 2. map(): transform each item
nums = [1, 2, 3, 4, 5]
print(list(map(lambda x: x * 2, nums)))         # [2, 4, 6, 8, 10]
print(list(map(str, nums)))                     # ['1', '2', '3', '4', '5']
print(list(map(int, ["10", "20"])))             # [10, 20]
print(list(map(lambda a, b: a + b, [1, 2], [10, 20])))   # [11, 22]

# 3. filter(): keep items that pass a test
print(list(filter(lambda x: x % 2 == 0, nums)))  # [2, 4]
words = ["apple", "", "kiwi", "", "fig"]
print(list(filter(None, words)))                # ['apple', 'kiwi', 'fig'] (removes falsy)

# 4. map + filter together: squares of the odd numbers
print(list(map(lambda x: x ** 2, filter(lambda x: x % 2, nums))))   # [1, 9, 25]

# 5. sorted() with key
names = ["Riya", "amit", "Karan", "bob"]
print(sorted(names))                            # ['Karan', 'Riya', 'amit', 'bob'] (uppercase first)
print(sorted(names, key=str.lower))             # ['amit', 'bob', 'Karan', 'Riya']
print(sorted(names, key=len))                   # ['bob', 'Riya', 'amit', 'Karan']
print(sorted(names, key=len, reverse=True))     # ['Karan', 'Riya', 'amit', 'bob']

# 6. Sorting a list of tuples / dicts
students = [("Amit", 78), ("Riya", 92), ("Karan", 65)]
print(sorted(students, key=lambda s: s[1]))     # by marks ascending
# [('Karan', 65), ('Amit', 78), ('Riya', 92)]

people = [{"name": "A", "age": 30}, {"name": "B", "age": 25}]
print(sorted(people, key=lambda p: p["age"]))
# [{'name': 'B', 'age': 25}, {'name': 'A', 'age': 30}]

# Sort by several keys: marks descending, then name ascending
data = [("x", 90), ("a", 90), ("m", 80)]
print(sorted(data, key=lambda t: (-t[1], t[0])))   # [('a', 90), ('x', 90), ('m', 80)]

# 7. max() / min() also accept key
print(max(students, key=lambda s: s[1]))        # ('Riya', 92)

# 8. reduce(): combine all items into a single value
print(reduce(lambda a, b: a * b, nums))         # 120  ((((1*2)*3)*4)*5)

# 9. List comprehension is often more readable than map/filter
print([x * 2 for x in nums if x > 2])           # [6, 8, 10]
