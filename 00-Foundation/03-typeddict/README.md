# TypedDict

`TypedDict` adds **type hints to a dictionary with fixed keys**, each key with its own value type.
At runtime it is still a plain `dict`: there's **no validation**. Your editor or type checker
(Pylance, mypy) catches wrong keys and types while you write code.

```python
from typing import TypedDict

class User(TypedDict):
    name: str
    age: int

u: User = {"name": "Rajesh", "age": 21}
```

## 📌 Topics Covered
- Defining a TypedDict (class syntax and functional syntax)
- It's just a `dict` at runtime: no validation, no conversion
- Optional keys: `total=False`, `Required[...]`, `NotRequired[...]`
- Nested TypedDicts, inheritance, typing functions that return JSON-like data
- Introspection: `__required_keys__`, `__optional_keys__`, `__annotations__`
- When to use TypedDict vs dataclass vs Pydantic

## Files
| File | Covers |
|---|---|
| [01_typeddict_basics.py](01_typeddict_basics.py) | Define, use, functional syntax, no runtime checks, introspection |
| [02_optional_keys.py](02_optional_keys.py) | `total=False`, `Required`, `NotRequired` |
| [03_nested_and_inheritance.py](03_nested_and_inheritance.py) | Nested dicts, inheritance, typing API/LLM messages |

## Quick Reference
| Syntax | Meaning |
|---|---|
| `class X(TypedDict): key: type` | All keys required |
| `class X(TypedDict, total=False)` | All keys optional |
| `key: NotRequired[type]` | This one key is optional |
| `key: Required[type]` | This one key is required (inside `total=False`) |
| `class Y(X): ...` | Inherit keys from X |

## TypedDict vs dataclass vs Pydantic
| | `TypedDict` | `@dataclass` | Pydantic |
|---|---|---|---|
| Runtime object | plain `dict` | class instance | class instance |
| Access | `d["key"]` | `obj.key` | `obj.key` |
| Runtime validation | ❌ | ❌ | ✅ |
| Best for | typing JSON/dicts you already have | internal data objects | untrusted input (see [04-pydantic](../04-pydantic/)) |

> Run a type checker to see TypedDict errors: `pip install mypy` → `mypy 01_typeddict_basics.py`

> Validating a TypedDict at runtime with Pydantic (see [04-pydantic/06_typeadapter.py](../04-pydantic/06_typeadapter.py))?
> On Python < 3.12 import it as `from typing_extensions import TypedDict`, not from `typing`.
