# 02. Basics

## 📌 Topics Covered
- Variables, naming rules, keywords
- Data types: numeric, string, boolean, None, sequence, mapping, set, binary
- Operators: arithmetic, assignment, comparison, logical, identity, membership, bitwise
- Indentation and its errors, single-line and multiline comments
- `print()` with `sep` and `end`
- Typecasting with `int()`, `float()`, `str()`, and `input()`

## Files
| File | Covers |
|---|---|
| [01_variables_and_keywords.py](01_variables_and_keywords.py) | Creating variables, naming rules, multiple assignment, keyword list |
| [02_data_types.py](02_data_types.py) | All built-in data types with `type()` |
| [03_operators.py](03_operators.py) | All 7 operator groups |
| [04_indentation_and_comments.py](04_indentation_and_comments.py) | Indentation rules, `IndentationError`, comments |
| [05_print_sep_end.py](05_print_sep_end.py) | `print()` parameters `sep` and `end` |
| [06_typecasting_and_input.py](06_typecasting_and_input.py) | Implicit/explicit conversion, `input()` |

## Quick Reference: Data Types
| Category | Types | Example |
|---|---|---|
| Numeric | `int`, `float`, `complex` | `10`, `3.14`, `2+3j` |
| Text | `str` | `"hello"` |
| Boolean | `bool` | `True`, `False` |
| None | `NoneType` | `None` |
| Sequence | `list`, `tuple`, `range` | `[1, 2]`, `(1, 2)`, `range(5)` |
| Mapping | `dict` | `{"a": 1}` |
| Set | `set`, `frozenset` | `{1, 2}` |
| Binary | `bytes`, `bytearray`, `memoryview` | `b"hi"` |

## Quick Reference: Operator Precedence (high → low)
`()` → `**` → `+x -x ~x` → `* / // %` → `+ -` → `<< >>` → `&` → `^` → `|`
→ comparisons, `is`, `in` → `not` → `and` → `or`
