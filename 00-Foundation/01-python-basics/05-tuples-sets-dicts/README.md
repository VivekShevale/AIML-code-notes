# 05. Tuples, Sets and Dictionaries

## 📌 Topics Covered
- Tuples: creating, accessing, immutability, packing and unpacking, methods
- Sets: add, update, remove, discard, pop, clear, union, intersection, difference,
  symmetric_difference (+ `_update` versions), issubset, issuperset, isdisjoint
- Dictionaries: get, keys, values, items, update, pop, popitem, setdefault, fromkeys, copy, clear, nested dicts
- Comparison table: list vs tuple vs set vs dict
- Dictionary and set comprehensions

## Files
| File | Covers |
|---|---|
| [01_tuples.py](01_tuples.py) | Creating, indexing, immutability, packing/unpacking, `count`, `index` |
| [02_sets.py](02_sets.py) | All set methods and operators |
| [03_dictionaries.py](03_dictionaries.py) | All dict methods, looping, nested dicts |
| [04_dict_set_comprehensions.py](04_dict_set_comprehensions.py) | `{k: v for ...}` and `{x for ...}` |

## Comparison: List vs Tuple vs Set vs Dict
| Feature | List | Tuple | Set | Dict |
|---|---|---|---|---|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` | `{1, 2, 3}` | `{"a": 1}` |
| Empty | `[]` | `()` | `set()` | `{}` |
| Ordered | ✅ | ✅ | ❌ | ✅ (insertion order, 3.7+) |
| Mutable | ✅ | ❌ | ✅ | ✅ |
| Duplicates | ✅ allowed | ✅ allowed | ❌ removed | ❌ keys unique (values can repeat) |
| Indexing | `lst[0]` | `tup[0]` | ❌ not supported | `d["key"]` |
| Items must be hashable | ❌ | ❌ | ✅ | ✅ keys only |
| Use when | Ordered changing data | Fixed records, dict keys | Uniqueness, fast `in` | Lookup by key |

## Quick Reference: Set Operators
| Method | Operator | Result |
|---|---|---|
| `a.union(b)` | `a \| b` | All items from both |
| `a.intersection(b)` | `a & b` | Common items |
| `a.difference(b)` | `a - b` | In `a`, not in `b` |
| `a.symmetric_difference(b)` | `a ^ b` | In exactly one of them |
| `a.issubset(b)` | `a <= b` | All of `a` is in `b` |
| `a.issuperset(b)` | `a >= b` | All of `b` is in `a` |
