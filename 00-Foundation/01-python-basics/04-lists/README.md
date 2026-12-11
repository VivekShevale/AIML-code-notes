# 04. Lists

## 📌 Topics Covered
- Creating lists, indexing and slicing, nested lists
- Methods: `append`, `extend`, `insert`, `remove`, `pop`, `clear`, `index`, `count`, `sort`, `reverse`, `copy`
- Built-ins: `len`, `min`, `max`, `sum`, `sorted`, `zip`, `list()`
- List comprehensions
- Practice: remove duplicates, matrix transpose, string-length counting

## Files
| File | Covers |
|---|---|
| [01_create_index_slice.py](01_create_index_slice.py) | Creating, indexing, slicing, modifying, nested lists |
| [02_list_methods.py](02_list_methods.py) | All 11 list methods |
| [03_builtin_functions.py](03_builtin_functions.py) | `len`, `min`, `max`, `sum`, `sorted`, `zip`, `list()` |
| [04_list_comprehensions.py](04_list_comprehensions.py) | Comprehension syntax, conditions, nested comprehensions |
| [practice/remove_duplicates.py](practice/remove_duplicates.py) | Remove duplicates (3 ways) |
| [practice/matrix_transpose.py](practice/matrix_transpose.py) | Transpose a matrix (3 ways) |
| [practice/string_length_count.py](practice/string_length_count.py) | Length of each string in a list |

## Quick Reference: List Methods
| Method | Action | Returns |
|---|---|---|
| `append(x)` | add one item at end | `None` |
| `extend(iter)` | add every item of an iterable | `None` |
| `insert(i, x)` | add item at index `i` | `None` |
| `remove(x)` | delete first occurrence of value `x` | `None` (ValueError if missing) |
| `pop(i)` | delete & return item at `i` (default last) | removed item |
| `clear()` | remove all items | `None` |
| `index(x)` | position of first `x` | `int` |
| `count(x)` | number of times `x` appears | `int` |
| `sort()` | sort in place (`reverse=`, `key=`) | `None` |
| `reverse()` | reverse in place | `None` |
| `copy()` | shallow copy | new list |

> `sort()` changes the list and returns `None`; `sorted()` returns a **new** list.
