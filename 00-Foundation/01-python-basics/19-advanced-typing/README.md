# 19. Advanced Typing

Builds on basic type hints ([07-functions/06_type_hints.py](../07-functions/06_type_hints.py)).
These tools make your editor and type checker catch bugs in generic containers, plugins,
callbacks and API responses: the code style used by FastAPI, Pydantic and LLM SDKs.

> **Type hints are NOT checked when the code runs.** Python ignores them at runtime.
> They are checked by **Pylance** (VS Code, as you type) or **mypy** (command line):
> ```sh
> pip install mypy
> mypy 01_typevar_generic_functions.py      # reports type errors, runs nothing
> ```
> In these files, lines that would be type errors are shown **commented out**, with the
> message the checker gives.

## 📌 Topics Covered
- `TypeVar`: generic functions, `bound=`, constrained TypeVars
- `Generic[T]`: generic classes (`Stack[T]`, `Repository[T]`, `Response[T]`)
- `Protocol`: structural typing ("duck typing" with checks), `@runtime_checkable`, Protocol vs ABC
- `Callable`: typing callbacks and functions as arguments, `ParamSpec` for decorators
- `Literal`, `Final`, `TypeAlias`, `@overload`

## Files
| File | Covers |
|---|---|
| [01_typevar_generic_functions.py](01_typevar_generic_functions.py) | `TypeVar`, bound, constrained |
| [02_generic_classes.py](02_generic_classes.py) | `Generic[T]`, multiple type params, API `Response[T]` |
| [03_protocol.py](03_protocol.py) | `Protocol`, `@runtime_checkable`, Protocol vs ABC |
| [04_callable_and_paramspec.py](04_callable_and_paramspec.py) | `Callable[[args], ret]`, callbacks, typed decorators |
| [05_literal_final_typealias_overload.py](05_literal_final_typealias_overload.py) | `Literal`, `Final`, `TypeAlias`, `@overload` |

## Quick Reference
| Tool | Example | Meaning |
|---|---|---|
| `TypeVar` | `T = TypeVar("T")` | "some type, the same everywhere it appears" |
| bound | `TypeVar("N", bound=Number)` | T must be Number or a subclass |
| constrained | `TypeVar("S", str, bytes)` | T must be exactly str or bytes |
| `Generic` | `class Box(Generic[T])` | a class parameterised by a type |
| `Protocol` | `class Readable(Protocol): def read(self) -> str: ...` | any class with these methods fits |
| `Callable` | `Callable[[int, str], bool]` | function taking (int, str) returning bool |
| `ParamSpec` | `P = ParamSpec("P")` | "the same parameters as the wrapped function" |
| `Literal` | `Literal["r", "w"]` | only these exact values |
| `Final` | `MAX: Final = 10` | must not be reassigned |
| `TypeAlias` | `UserId: TypeAlias = int` | a readable name for a type |
| `@overload` | several signatures for one function | return type depends on argument types |

## Python 3.12+ syntax (shorter, same meaning)
| 3.11 and older (used in these files) | 3.12+ |
|---|---|
| `T = TypeVar("T")` + `def first(items: list[T]) -> T` | `def first[T](items: list[T]) -> T` |
| `class Box(Generic[T])` | `class Box[T]` |
| `UserId: TypeAlias = int` | `type UserId = int` |

## Protocol vs ABC
| | `abc.ABC` | `typing.Protocol` |
|---|---|---|
| Must inherit from it? | Yes | No (structural: matching methods is enough) |
| Checked at runtime | Yes (can't instantiate if methods missing) | Only with `@runtime_checkable` + `isinstance` |
| Best for | Your own class hierarchy | Accepting third-party objects that "look right" |
