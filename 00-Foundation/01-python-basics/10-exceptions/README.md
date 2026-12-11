# 10. Errors and Exceptions

## 📌 Topics Covered
- Syntax errors vs exceptions
- `try` / `except` / `else` / `finally`
- Multiple `except` blocks, catching several exceptions, the exception object
- `raise`, re-raising, exception chaining (`raise ... from ...`)
- Custom exception classes

## Files
| File | Covers |
|---|---|
| [01_try_except_else_finally.py](01_try_except_else_finally.py) | Full `try` structure, multiple excepts, exception object, nested try |
| [02_raise_custom_exceptions.py](02_raise_custom_exceptions.py) | `raise`, re-raise, chaining, custom exceptions (bank example) |

## Error vs Exception
| Syntax error | Exception |
|---|---|
| Code is invalid, the program never starts | Code is valid, but something fails while it runs |
| `print("hi"` → `SyntaxError` | `10 / 0` → `ZeroDivisionError` |
| Fix the code | Handle it with `try` / `except` |

## Flow of try / except / else / finally
```
try:      code that might fail
except:   runs ONLY if an error happened in try
else:     runs ONLY if NO error happened
finally:  ALWAYS runs (cleanup: close files, connections)
```

## Common Built-in Exceptions
| Exception | Raised when | Example |
|---|---|---|
| `ZeroDivisionError` | dividing by zero | `10 / 0` |
| `ValueError` | right type, wrong value | `int("abc")` |
| `TypeError` | wrong type for an operation | `"5" + 5` |
| `IndexError` | list index out of range | `[1, 2][5]` |
| `KeyError` | dict key not found | `{"a": 1}["b"]` |
| `NameError` | variable not defined | `print(xyz)` |
| `AttributeError` | object has no such attribute | `"hi".push()` |
| `FileNotFoundError` | file doesn't exist | `open("no.txt")` |
| `ImportError` / `ModuleNotFoundError` | import fails | `import nomodule` |
| `StopIteration` | iterator has no more items | `next(iter([]))` |
| `RecursionError` | recursion too deep | infinite recursion |
| `AssertionError` | `assert` condition is False | `assert 1 == 2` |
| `KeyboardInterrupt` | user presses Ctrl+C | — |

Hierarchy: `BaseException` → `Exception` → (`ArithmeticError` → `ZeroDivisionError`), (`LookupError` → `IndexError`, `KeyError`), ...

> Catch **specific** exceptions. Avoid a bare `except:`, which also hides bugs and Ctrl+C.
