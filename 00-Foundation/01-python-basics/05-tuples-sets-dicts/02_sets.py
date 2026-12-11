"""
Topic: Sets
-----------
A set is an UNORDERED collection of UNIQUE, hashable items. Syntax: {item1, item2}

- Duplicates are removed automatically.
- No indexing or slicing (no order).
- Very fast membership test (x in s).
- Empty set must be set(), because {} creates an empty dict.
- frozenset = immutable version of set.
"""

# 1. Creating sets
s = {1, 2, 3, 3, 2}
print(s)                         # {1, 2, 3}
empty = set()
print(type(empty), type({}))     # <class 'set'> <class 'dict'>
print(set("hello"))              # {'h', 'e', 'l', 'o'} (order may vary)
print(set([1, 1, 2]))            # {1, 2}

# 2. Adding items
fruits = {"apple", "mango"}
fruits.add("kiwi")               # add ONE item
fruits.update(["grape", "pear"]) # add MANY items from any iterable
print(fruits)                    # {'apple', 'mango', 'kiwi', 'grape', 'pear'}

# 3. Removing items
fruits.remove("kiwi")            # raises KeyError if missing
fruits.discard("banana")         # no error if missing
item = fruits.pop()              # removes and returns an ARBITRARY item
print("Popped:", item)
fruits.clear()                   # removes everything
print(fruits)                    # set()

# 4. Set operations (return a NEW set)
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a.union(b))                # {1, 2, 3, 4, 5, 6}   same as a | b
print(a.intersection(b))         # {3, 4}               same as a & b
print(a.difference(b))           # {1, 2}               same as a - b
print(a.symmetric_difference(b)) # {1, 2, 5, 6}         same as a ^ b

# 5. _update versions (modify the set IN PLACE, return None)
x = {1, 2, 3}
x.intersection_update({2, 3, 4})
print(x)                         # {2, 3}

x = {1, 2, 3}
x.difference_update({2})
print(x)                         # {1, 3}

x = {1, 2, 3}
x.symmetric_difference_update({3, 4})
print(x)                         # {1, 2, 4}
# (update() itself is the in-place version of union)

# 6. Relationship checks
small = {1, 2}
big = {1, 2, 3, 4}
other = {7, 8}
print(small.issubset(big))       # True   every item of small is in big
print(big.issuperset(small))     # True   big contains all of small
print(small.isdisjoint(other))   # True   no common items
print(small.isdisjoint(big))     # False

# 7. copy() and other built-ins
c = big.copy()
print(c, len(c), 3 in c)         # {1, 2, 3, 4} 4 True

# 8. frozenset: immutable, can be a dict key or set item
fs = frozenset([1, 2, 3])
# fs.add(4)                      # AttributeError
print(fs | {4})                  # frozenset({1, 2, 3, 4})

# 9. Practical use: remove duplicates from a list
emails = ["a@x.com", "b@x.com", "a@x.com"]
print(list(set(emails)))         # ['a@x.com', 'b@x.com'] (order not kept)
