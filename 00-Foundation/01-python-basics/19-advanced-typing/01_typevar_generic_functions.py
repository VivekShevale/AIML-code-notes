"""
Topic: TypeVar and Generic Functions
------------------------------------
Problem: def first(items: list) -> object  loses information. If you pass list[str],
the checker no longer knows the result is a str.

A TypeVar is a placeholder for "some type", the SAME type everywhere it appears:

    T = TypeVar("T")
    def first(items: list[T]) -> T: ...     # list[str] in -> str out

| Kind                     | Syntax                          | Allowed types               |
|--------------------------|---------------------------------|-----------------------------|
| Plain                    | TypeVar("T")                    | anything                    |
| Bound                    | TypeVar("T", bound=Base)        | Base or any subclass        |
| Constrained              | TypeVar("T", str, bytes)        | exactly one of the listed   |

Python 3.12+ shorter syntax:  def first[T](items: list[T]) -> T
Type hints are checked by mypy/Pylance, not at runtime.
"""

from dataclasses import dataclass
from typing import Hashable, TypeVar

T = TypeVar("T")
K = TypeVar("K", bound=Hashable)


# 1. A generic function: output type follows input type
def first(items: list[T]) -> T:
    return items[0]


name = first(["Rajesh", "Ramesh"])      # checker knows: str
score = first([91, 85])                 # checker knows: int
print(name.upper(), score + 1)          # RAJESH 92
# first([1, 2]).upper()   -> mypy: "int" has no attribute "upper"


# 2. Several uses of the same TypeVar must match
def pair(a: T, b: T) -> tuple[T, T]:
    return (a, b)


print(pair("ram", "suresh"))            # ('ram', 'suresh')


# 3. Two different TypeVars
V = TypeVar("V")


def invert(d: dict[K, V]) -> dict[V, K]:
    return {v: k for k, v in d.items()}


roll_to_name = invert({"Rajesh": 1, "Ram": 2})
print(roll_to_name)                     # {1: 'Rajesh', 2: 'Ram'}


# 4. Bound TypeVar: must be a given class or a subclass
@dataclass
class Model:
    name: str
    accuracy: float


@dataclass
class LLM(Model):
    context_window: int


M = TypeVar("M", bound=Model)


def best(models: list[M]) -> M:
    return max(models, key=lambda m: m.accuracy)   # .accuracy is safe: every M is a Model


top = best([LLM("small", 0.81, 8000), LLM("large", 0.93, 200000)])
print(top.name, top.context_window)     # large 200000   (still typed as LLM, not just Model)
# best([1, 2])   -> mypy: Value of type variable "M" of "best" cannot be "int"


# 5. Constrained TypeVar: exactly one of the listed types
S = TypeVar("S", str, bytes)


def concat(a: S, b: S) -> S:
    return a + b


print(concat("ab", "cd"), concat(b"ab", b"cd"))   # abcd b'abcd'
# concat("ab", b"cd")   -> mypy: Value of type variable "S" of "concat" cannot be "Sequence[object]"


# 6. Runtime: hints are ignored, so wrong types still run (and may fail later)
print(first(("tuple", "works", "too")))   # type: ignore[arg-type]
# tuple   (mypy: incompatible type "tuple[str, str, str]"; expected "list[...]", but it runs)
