# 18. Copy: Shallow vs Deep

In Python, variables are **names pointing to objects**. `b = a` does **not** copy anything:
both names point to the same object. Copying matters for **mutable** objects (list, dict,
set, custom objects), especially **nested** ones, and it's behind many beginner bugs.

## 📌 Topics Covered
- Assignment vs copy: `id()`, `is`, mutable vs immutable
- Shallow copy: `copy.copy`, `list()`, `[:]`, `.copy()`, `dict()`, `{**d}`; nested items stay **shared**
- Deep copy: `copy.deepcopy`, fully independent, its cost, self-references (the memo)
- Copying custom objects: `__copy__`, `__deepcopy__`, `dataclasses.replace`
- Common bugs and their fixes: mutable default arguments, `[[0]*3]*3`, shared config dicts,
  reusing one list in loops, functions that change the caller's list

## Files
| File | Covers |
|---|---|
| [01_assignment_vs_copy.py](01_assignment_vs_copy.py) | Names vs objects, `id`, `is`, mutable vs immutable |
| [02_shallow_copy.py](02_shallow_copy.py) | All shallow-copy methods and the shared-nested-items trap |
| [03_deep_copy.py](03_deep_copy.py) | `deepcopy`, cost, self-referencing objects |
| [04_copying_custom_objects.py](04_copying_custom_objects.py) | Objects with list attributes, `__copy__`, `__deepcopy__`, `dataclasses.replace` |
| [05_common_copy_bugs.py](05_common_copy_bugs.py) | Five classic bugs, each with a fix |

## Assignment vs Shallow vs Deep
| | `b = a` | `b = copy.copy(a)` | `b = copy.deepcopy(a)` |
|---|---|---|---|
| New outer object? | ❌ same object | ✅ | ✅ |
| New inner (nested) objects? | ❌ | ❌ shared | ✅ |
| Change `b[0] = x` affects `a`? | ✅ yes | ❌ no | ❌ no |
| Change `b[0].append(x)` affects `a`? | ✅ yes | ✅ **yes** | ❌ no |
| Speed | instant | fast | slower (copies everything) |

## Shallow-copy Shortcuts
| Type | Ways to shallow copy |
|---|---|
| list | `a.copy()`, `a[:]`, `list(a)`, `copy.copy(a)` |
| dict | `d.copy()`, `dict(d)`, `{**d}`, `copy.copy(d)` |
| set | `s.copy()`, `set(s)` |

> Immutable objects (int, str, tuple of immutables) never need copying: they can't change.
