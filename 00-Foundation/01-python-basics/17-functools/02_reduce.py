"""
Topic: functools.reduce
-----------------------
reduce(func, iterable, initializer) folds a sequence into ONE value by applying
func(accumulator, item) again and again:

    reduce(f, [a, b, c])          ->  f(f(a, b), c)
    reduce(f, [a, b, c], init)    ->  f(f(f(init, a), b), c)

- Without an initializer, an EMPTY sequence raises TypeError.
- For common cases, built-ins are clearer and faster: sum(), max(), min(), math.prod(), "".join().
- Use reduce when there's no built-in for the combination you need.
"""

import math
import operator
from functools import reduce

nums = [1, 2, 3, 4, 5]

# 1. How reduce works step by step
def add(acc, x):
    print(f"  acc={acc}, x={x} -> {acc + x}")
    return acc + x


total = reduce(add, nums)
#   acc=1, x=2 -> 3
#   acc=3, x=3 -> 6
#   acc=6, x=4 -> 10
#   acc=10, x=5 -> 15
print("Total:", total)                          # Total: 15

# 2. With lambdas and the operator module
print(reduce(lambda a, b: a * b, nums))         # 120
print(reduce(operator.mul, nums))               # 120
print(reduce(lambda a, b: a if a > b else b, [3, 9, 2, 7]))   # 9

# 3. The initializer: starting value (and safety for empty lists)
print(reduce(operator.add, nums, 100))          # 115
print(reduce(operator.add, [], 0))              # 0
try:
    reduce(operator.add, [])
except TypeError as e:
    print("Error:", e)                          # Error: reduce() of empty iterable with no initial value

# 4. Prefer built-ins when they exist
print(sum(nums), max(nums), math.prod(nums))    # 15 5 120

# The same with a plain loop (often the most readable)
product = 1
for n in nums:
    product *= n
print(product)                                  # 120

# 5. Where reduce is genuinely handy
# Flatten a list of lists (one level)
nested = [[1, 2], [3], [4, 5]]
print(reduce(operator.add, nested, []))         # [1, 2, 3, 4, 5]

# Merge several dicts (later ones win)
configs = [{"model": "haiku", "temp": 0.7}, {"temp": 0.2}, {"max_tokens": 512}]
print(reduce(lambda a, b: {**a, **b}, configs, {}))
# {'model': 'haiku', 'temp': 0.2, 'max_tokens': 512}

# GCD of many numbers
print(reduce(math.gcd, [48, 36, 120]))          # 12

# Apply a pipeline of functions to a value
steps = [str.strip, str.lower, lambda s: s.replace(" ", "_")]
print(reduce(lambda value, fn: fn(value), steps, "  Hello World  "))   # hello_world

# Count words into a dict
words = "ram ramesh ram suresh ram".split()
counts = reduce(lambda acc, w: {**acc, w: acc.get(w, 0) + 1}, words, {})
print(counts)                                   # {'ram': 3, 'ramesh': 1, 'suresh': 1}
