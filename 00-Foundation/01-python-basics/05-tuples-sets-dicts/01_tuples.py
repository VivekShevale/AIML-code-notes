"""
Topic: Tuples
-------------
A tuple is an ORDERED, IMMUTABLE collection. Syntax: (item1, item2, ...)

- Allows duplicates and mixed types.
- Cannot add, remove or change items after creation.
- Faster and lighter than lists; can be used as dict keys (lists cannot).
- Only 2 methods: count(), index().
"""

# 1. Creating tuples
t1 = (1, 2, 3)
t2 = ("Rajesh", 21, 8.7)          # mixed types
t3 = ()                          # empty tuple
t4 = (5,)                        # single item: trailing comma is REQUIRED
not_tuple = (5)                  # just the int 5 in brackets
t5 = tuple([1, 2, 3])            # from a list
t6 = 1, 2, 3                     # brackets are optional
print(type(t4), type(not_tuple)) # <class 'tuple'> <class 'int'>
print(t5, t6)                    # (1, 2, 3) (1, 2, 3)

# 2. Accessing: indexing and slicing (same as lists)
colors = ("red", "green", "blue", "yellow")
print(colors[0])                 # red
print(colors[-1])                # yellow
print(colors[1:3])               # ('green', 'blue')
print(colors[::-1])              # ('yellow', 'blue', 'green', 'red')
print(len(colors))               # 4
print("red" in colors)           # True

# 3. Immutability
try:
    colors[0] = "black"
except TypeError as e:
    print("Error:", e)           # Error: 'tuple' object does not support item assignment

# Workaround: convert -> change -> convert back
temp = list(colors)
temp[0] = "black"
colors = tuple(temp)
print(colors)                    # ('black', 'green', 'blue', 'yellow')

# A tuple holding a mutable object: the object itself can still change
t = (1, [2, 3])
t[1].append(4)
print(t)                         # (1, [2, 3, 4])

# 4. Packing and unpacking
student = ("Amit", 20, "CSE")    # packing: values -> one tuple
name, age, branch = student      # unpacking: tuple -> variables
print(name, age, branch)         # Amit 20 CSE

first, *rest = (10, 20, 30, 40)  # * collects the remaining items into a list
print(first, rest)               # 10 [20, 30, 40]

a, b = 1, 2
a, b = b, a                      # swapping works by packing and unpacking
print(a, b)                      # 2 1

# 5. Methods: count() and index()
nums = (1, 2, 2, 3, 2)
print(nums.count(2))             # 3  (occurrences of 2)
print(nums.index(3))             # 3  (first position of 3)

# 6. Operations
print((1, 2) + (3, 4))           # (1, 2, 3, 4)   concatenation
print(("hi",) * 3)               # ('hi', 'hi', 'hi')  repetition
print(min(nums), max(nums), sum(nums))   # 1 3 10

# 7. Tuple as a dict key (lists are not allowed)
locations = {(19.07, 72.87): "Mumbai"}
print(locations[(19.07, 72.87)]) # Mumbai

# 8. Returning several values from a function (a tuple is returned)
def min_max(values):
    return min(values), max(values)

low, high = min_max([4, 9, 1])
print(low, high)                 # 1 9
