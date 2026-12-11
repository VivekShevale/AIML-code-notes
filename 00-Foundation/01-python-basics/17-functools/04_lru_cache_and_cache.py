"""
Topic: lru_cache and cache (Memoization)
----------------------------------------
Memoization = remember the result for each set of arguments, and return the stored
result next time instead of recomputing.

| Decorator              | Keeps                                        |
|------------------------|----------------------------------------------|
| @lru_cache(maxsize=128)| the 128 most recently used results (LRU)     |
| @lru_cache(maxsize=None) / @cache | every result, forever (unbounded) |

func.cache_info()  -> hits, misses, maxsize, currsize
func.cache_clear() -> empty the cache

Rules:
- Arguments must be HASHABLE (int, str, tuple...). Lists/dicts raise TypeError.
- Only cache PURE functions (same input -> same output, no side effects).
- Don't cache results that change over time (current prices, live API data) without a reset plan.
Timings are approximate and vary per machine.
"""

import time
from functools import cache, lru_cache


# 1. Slow recursive Fibonacci (recomputes the same values again and again)
def fib_slow(n):
    return n if n < 2 else fib_slow(n - 1) + fib_slow(n - 2)


@lru_cache(maxsize=None)
def fib_fast(n):
    return n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)


start = time.perf_counter()
print(fib_slow(30))                     # 832040
print(f"  no cache: {time.perf_counter() - start:.3f}s")    # e.g. 0.250s

start = time.perf_counter()
print(fib_fast(30))                     # 832040
print(f"  lru_cache: {time.perf_counter() - start:.6f}s")   # e.g. 0.000030s

print(fib_fast(200))                    # 280571172992510140037611932413038677189525   (instant)

# 2. cache_info and cache_clear
print(fib_fast.cache_info())
# CacheInfo(hits=199, misses=201, maxsize=None, currsize=201)
fib_fast.cache_clear()
print(fib_fast.cache_info())
# CacheInfo(hits=0, misses=0, maxsize=None, currsize=0)


# 3. @cache: shorter name for an unbounded cache (Python 3.9+)
@cache
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


print(factorial(10), factorial.cache_info().currsize)   # 3628800 10


# 4. maxsize: keep only the most recently used results
@lru_cache(maxsize=2)
def square(n):
    print(f"  computing {n}^2")
    return n * n


square(2)                               #   computing 2^2
square(3)                               #   computing 3^2
square(2)                               # (cached, nothing printed)
square(4)                               #   computing 4^2   (cache full: 3 is evicted, least recently used)
square(3)                               #   computing 3^2   (3 was evicted, so it's recomputed)
print(square.cache_info())              # CacheInfo(hits=1, misses=4, maxsize=2, currsize=2)


# 5. Only hashable arguments
@lru_cache
def total(items):
    return sum(items)


try:
    total([1, 2, 3])
except TypeError as e:
    print("Error:", e)                  # Error: unhashable type: 'list'
print(total((1, 2, 3)))                 # 6   (pass a tuple instead)


# 6. Practical: cache an expensive lookup (e.g. embedding or tokenizer call)
@lru_cache(maxsize=1024)
def embed(text: str) -> tuple:
    time.sleep(0.1)                     # pretend this is a slow model call
    return tuple(ord(c) % 7 for c in text[:4])


start = time.perf_counter()
for word in ["ram", "suresh", "ram", "ram", "suresh"]:
    embed(word)
print(f"5 calls, 2 unique: {time.perf_counter() - start:.1f}s")   # e.g. 5 calls, 2 unique: 0.2s
print(embed.cache_info().hits)          # 3
