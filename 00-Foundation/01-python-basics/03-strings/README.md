# 03. Strings

## 📌 Topics Covered
- String representation (single, double, triple quotes, multiline)
- Operations: concatenation `+`, repetition `*`, membership `in`
- Indexing, negative indexing, slicing `[start:end:step]`
- All string methods: case, search, split/join, cleanup/alignment, validation, formatting/translation
- f-strings

## Files
| File | Covers |
|---|---|
| [01_string_basics.py](01_string_basics.py) | Quotes, multiline, concatenation, repetition, `in`, immutability |
| [02_indexing_slicing.py](02_indexing_slicing.py) | Positive/negative indexing, slicing with step, reversing |
| [03_case_methods.py](03_case_methods.py) | `upper`, `lower`, `title`, `capitalize`, `swapcase`, `casefold` |
| [04_search_methods.py](04_search_methods.py) | `find`, `rfind`, `index`, `rindex`, `count`, `startswith`, `endswith` |
| [05_split_join_methods.py](05_split_join_methods.py) | `split`, `rsplit`, `splitlines`, `partition`, `rpartition`, `join` |
| [06_cleanup_alignment.py](06_cleanup_alignment.py) | `strip`, `lstrip`, `rstrip`, `center`, `ljust`, `rjust`, `zfill`, `expandtabs` |
| [07_validation_methods.py](07_validation_methods.py) | All 12 `is*()` methods |
| [08_format_translate.py](08_format_translate.py) | `format`, `format_map`, `replace`, `maketrans`, `translate`, `encode` |
| [09_f_strings.py](09_f_strings.py) | f-string expressions, formatting specs, debugging `=` |

## Quick Reference: Indexing
```
 P   y   t   h   o   n
 0   1   2   3   4   5     <- positive index
-6  -5  -4  -3  -2  -1     <- negative index
```
- `s[start:end]` → `end` is **excluded**
- `s[::-1]` → reversed string
- Strings are **immutable**: every method returns a **new** string.

## Quick Reference: find vs index
| Method | Not found |
|---|---|
| `find()` / `rfind()` | returns `-1` |
| `index()` / `rindex()` | raises `ValueError` |

## Quick Reference: isdigit vs isdecimal vs isnumeric
| Value | `isdecimal` | `isdigit` | `isnumeric` |
|---|---|---|---|
| `"123"` | True | True | True |
| `"²"` (superscript) | False | True | True |
| `"½"` | False | False | True |
