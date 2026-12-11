# 17. functools

`functools` is a built-in module of tools that work **on functions**: pre-filling arguments,
folding a list into one value, caching results, and writing correct decorators.

## 📌 Topics Covered
- `partial`: pre-fill some arguments of a function
- `reduce`: combine a sequence into one value (with an initializer); when to prefer `sum`/`max`/a loop
- `wraps`: keep `__name__` / `__doc__` when writing decorators
- `lru_cache` and `cache`: memoization, `cache_info()`, `cache_clear()`, `maxsize`, hashable-only arguments
- `cached_property`: compute an attribute once, reset with `del`
- `singledispatch`: one function, different code per argument type
- `total_ordering`: write `__eq__` + one comparison, get the rest

## Files
| File | Covers |
|---|---|
| [01_partial.py](01_partial.py) | `partial` with your functions and built-ins (`int(base=2)`, `sorted(key=)`) |
| [02_reduce.py](02_reduce.py) | `reduce`, initializer, `reduce` vs `sum`/`max`/loop |
| [03_wraps.py](03_wraps.py) | The decorator metadata problem and the `@wraps` fix |
| [04_lru_cache_and_cache.py](04_lru_cache_and_cache.py) | Caching with timing, `cache_info`, `maxsize`, unhashable arguments |
| [05_cached_property.py](05_cached_property.py) | `cached_property` vs `property`, invalidation |
| [06_singledispatch_total_ordering.py](06_singledispatch_total_ordering.py) | Type-based dispatch and auto-generated comparisons |

## Quick Reference
| Tool | One-line use |
|---|---|
| `partial(f, x=1)` | new function with `x` already set |
| `reduce(f, items, init)` | `f(f(f(init, a), b), c)` |
| `@wraps(func)` | inside a decorator, copy `func`'s name/docstring to the wrapper |
| `@lru_cache(maxsize=128)` | remember the last 128 results |
| `@cache` | remember ALL results (same as `lru_cache(maxsize=None)`) |
| `@cached_property` | method computed once on first access, then stored |
| `@singledispatch` | choose an implementation by the first argument's type |
| `@total_ordering` | fill in `<=`, `>`, `>=` from `__eq__` + `__lt__` |

## `property` vs `cached_property` vs `lru_cache`
| | `@property` | `@cached_property` | `@lru_cache` |
|---|---|---|---|
| Recomputed each access | yes | no (once per object) | no (once per argument set) |
| Takes arguments | no | no | yes |
| Stored where | nowhere | on the instance (`__dict__`) | in the function's cache |
| Reset | n/a | `del obj.attr` | `func.cache_clear()` |
