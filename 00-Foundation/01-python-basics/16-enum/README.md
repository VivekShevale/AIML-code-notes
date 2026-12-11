# 16. Enum

An **Enum** (enumeration) is a fixed set of named constants. Instead of passing around
magic strings like `"admin"` or numbers like `2`, you use `Role.ADMIN`, so typos become
errors and your editor can autocomplete the allowed values.

```python
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2

Color.RED.name    # 'RED'
Color.RED.value   # 1
```

## 📌 Topics Covered
- Enum basics: `.name`, `.value`, iteration, `len`, membership, lookup by value / name, comparison with `is`
- Enums vs plain constants
- `auto()`, `@unique`, aliases
- `StrEnum`, `IntEnum`, `Flag` / `IntFlag` (permission bits with `|`, `&`, `in`)
- Enums in practice: methods and properties, `match`-case, JSON serialization, LLM app config

## Files
| File | Covers |
|---|---|
| [01_enum_basics.py](01_enum_basics.py) | Creating and using enums, lookup, comparison, enums vs constants |
| [02_auto_unique_aliases.py](02_auto_unique_aliases.py) | `auto()`, custom `_generate_next_value_`, aliases, `@unique` |
| [03_strenum_intenum_flag.py](03_strenum_intenum_flag.py) | `StrEnum`, `IntEnum`, `Flag`, `IntFlag` |
| [04_enums_in_practice.py](04_enums_in_practice.py) | Methods, `match`-case, JSON, LLM model/role config |

## Quick Reference
| Code | Result |
|---|---|
| `Color.RED` | the member |
| `Color.RED.name` / `.value` | `'RED'` / `1` |
| `Color(1)` | lookup by **value** → `Color.RED` |
| `Color["RED"]` | lookup by **name** → `Color.RED` |
| `list(Color)` | all members (aliases skipped) |
| `Color.RED in Color` | `True` |
| `Color.RED is Color.RED` | `True` (members are singletons) |
| `Color.__members__` | name → member mapping (includes aliases) |

## Which Enum type?
| Type | Members behave like | Use for |
|---|---|---|
| `Enum` | only themselves | general fixed choices (status, color) |
| `StrEnum` (3.11+) | `str` | values sent to APIs / JSON / DB (`"admin"`) |
| `IntEnum` | `int` | numeric codes that must compare with ints (HTTP status, priority) |
| `Flag` / `IntFlag` | combinable bits | permissions, feature toggles (`READ \| WRITE`) |
