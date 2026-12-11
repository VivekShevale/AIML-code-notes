# 07. Functions

## 📌 Topics Covered
- Defining functions, parameters, return values, default and keyword arguments
- `*args` and `**kwargs`
- Scope: local, global (and `nonlocal`)
- Recursion
- `lambda`, `map`, `filter`, `sorted(key=...)`
- Type hints

## Files
| File | Covers |
|---|---|
| [01_function_basics.py](01_function_basics.py) | `def`, parameters vs arguments, `return`, default and keyword arguments |
| [02_args_kwargs.py](02_args_kwargs.py) | Variable number of arguments, unpacking with `*` / `**` |
| [03_scope.py](03_scope.py) | LEGB rule, `global`, `nonlocal` |
| [04_recursion.py](04_recursion.py) | Base case + recursive case, factorial, Fibonacci, sum of digits |
| [05_lambda_map_filter_sorted.py](05_lambda_map_filter_sorted.py) | Anonymous functions and higher-order functions |
| [06_type_hints.py](06_type_hints.py) | Annotating parameters and return types |

## Quick Reference: Parameter Order
```python
def func(positional, default=10, *args, keyword_only, **kwargs):
    ...
```
| Kind | Example call |
|---|---|
| Positional | `func(1)` |
| Keyword | `func(positional=1)` |
| Default | used when the argument is not passed |
| `*args` | extra positional values → tuple |
| `**kwargs` | extra keyword values → dict |

## Quick Reference: Scope (LEGB)
Python looks up a name in this order: **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in.
