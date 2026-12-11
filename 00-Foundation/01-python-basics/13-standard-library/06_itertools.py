"""
Topic: itertools
----------------
Fast, memory-efficient iterator building blocks. Most return ITERATORS (lazy),
so wrap them in list() to see the values.

| Group          | Functions                                                    |
|----------------|--------------------------------------------------------------|
| Infinite       | count, cycle, repeat                                         |
| Terminating    | accumulate, chain, compress, dropwhile, takewhile, filterfalse, groupby, islice, pairwise, starmap, zip_longest, tee, batched (3.12+) |
| Combinatoric   | product, permutations, combinations, combinations_with_replacement |
"""

import itertools as it
import operator

# ---------- Infinite iterators (always limit them!) ----------
# 1. count(start, step)
print(list(it.islice(it.count(10, 5), 4)))          # [10, 15, 20, 25]

# 2. cycle(iterable)
print(list(it.islice(it.cycle("AB"), 5)))           # ['A', 'B', 'A', 'B', 'A']

# 3. repeat(value, times)
print(list(it.repeat("hi", 3)))                     # ['hi', 'hi', 'hi']

# ---------- Terminating iterators ----------
# 4. accumulate: running totals (or any binary function)
print(list(it.accumulate([1, 2, 3, 4])))            # [1, 3, 6, 10]
print(list(it.accumulate([1, 2, 3, 4], operator.mul)))   # [1, 2, 6, 24]

# 5. chain: join iterables
print(list(it.chain([1, 2], (3,), "ab")))           # [1, 2, 3, 'a', 'b']
print(list(it.chain.from_iterable([[1], [2, 3]])))  # [1, 2, 3]  (flatten one level)

# 6. compress: filter by a mask
print(list(it.compress("ABCD", [1, 0, 1, 0])))      # ['A', 'C']

# 7. takewhile / dropwhile
nums = [1, 3, 5, 6, 7]
print(list(it.takewhile(lambda x: x < 5, nums)))    # [1, 3]
print(list(it.dropwhile(lambda x: x < 5, nums)))    # [5, 6, 7]

# 8. filterfalse: opposite of filter
print(list(it.filterfalse(lambda x: x % 2, range(6))))   # [0, 2, 4]

# 9. islice: slice any iterator
print(list(it.islice(range(100), 2, 10, 3)))        # [2, 5, 8]

# 10. groupby: groups CONSECUTIVE equal keys (sort first!)
data = sorted(["apple", "avocado", "banana", "blueberry", "cherry"], key=lambda w: w[0])
for letter, group in it.groupby(data, key=lambda w: w[0]):
    print(letter, list(group))
# a ['apple', 'avocado']
# b ['banana', 'blueberry']
# c ['cherry']

# 11. pairwise: overlapping pairs
print(list(it.pairwise([1, 2, 3, 4])))              # [(1, 2), (2, 3), (3, 4)]

# 12. starmap: unpack tuples as arguments
print(list(it.starmap(pow, [(2, 3), (3, 2)])))      # [8, 9]

# 13. zip_longest: zip without losing extra items
print(list(it.zip_longest("ab", [1, 2, 3], fillvalue="-")))   # [('a', 1), ('b', 2), ('-', 3)]

# 14. tee: split one iterator into n independent ones
a, b = it.tee(iter([1, 2, 3]))
print(list(a), list(b))                             # [1, 2, 3] [1, 2, 3]

# 15. Batching (manual version; Python 3.12+ has itertools.batched)
def batched(iterable, n):
    iterator = iter(iterable)
    while batch := tuple(it.islice(iterator, n)):
        yield batch


print(list(batched(range(7), 3)))                   # [(0, 1, 2), (3, 4, 5), (6,)]

# ---------- Combinatoric iterators ----------
# 16. product: cartesian product (nested loops)
print(list(it.product("AB", [1, 2])))               # [('A', 1), ('A', 2), ('B', 1), ('B', 2)]
print(len(list(it.product([0, 1], repeat=3))))      # 8

# 17. permutations: order matters
print(list(it.permutations("ABC", 2)))
# [('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('C', 'A'), ('C', 'B')]

# 18. combinations: order doesn't matter, no repeats
print(list(it.combinations("ABC", 2)))              # [('A', 'B'), ('A', 'C'), ('B', 'C')]

# 19. combinations_with_replacement
print(list(it.combinations_with_replacement("AB", 2)))   # [('A', 'A'), ('A', 'B'), ('B', 'B')]

# 20. Practical: hyperparameter grid search
grid = {"lr": [0.01, 0.1], "batch": [16, 32]}
for lr, batch in it.product(grid["lr"], grid["batch"]):
    print(f"train(lr={lr}, batch={batch})")
# train(lr=0.01, batch=16)
# train(lr=0.01, batch=32)
# train(lr=0.1, batch=16)
# train(lr=0.1, batch=32)
