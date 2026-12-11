"""
Topic: Type Hints
-----------------
Type hints describe the EXPECTED types of variables, parameters and return values.

    def func(param: type, other: type = default) -> return_type:

- Python does NOT enforce them at runtime; they are documentation for humans and tools.
- Editors (VS Code/Pylance) and checkers (mypy) use them to catch bugs before running.
- Heavily used in modern AI/backend code (FastAPI, Pydantic, LangChain).
"""

from typing import Any, Callable, Optional

# 1. Variable annotations
name: str = "Ramesh"
age: int = 21
cgpa: float = 8.7
is_active: bool = True


# 2. Function parameters and return type
def add(a: int, b: int) -> int:
    return a + b


print(add(3, 4))                        # 7


# 3. No return value -> None
def greet(name: str) -> None:
    print(f"Hello, {name}")


greet("Amit")                           # Hello, Amit


# 4. Collections (Python 3.9+: use built-in list, dict, tuple, set directly)
def average(marks: list[float]) -> float:
    return sum(marks) / len(marks)


def word_count(words: list[str]) -> dict[str, int]:
    return {w: len(w) for w in words}


def min_max(nums: list[int]) -> tuple[int, int]:
    return min(nums), max(nums)


print(average([80, 90, 70]))            # 80.0
print(word_count(["ai", "python"]))     # {'ai': 2, 'python': 6}
print(min_max([4, 1, 9]))               # (1, 9)


# 5. Optional / union: value can be one type OR another
def find_user(user_id: int) -> str | None:      # Python 3.10+ syntax
    users = {1: "Ramesh", 2: "Riya"}
    return users.get(user_id)


def find_age(name: str) -> Optional[int]:       # older equivalent of int | None
    return {"Ramesh": 21}.get(name)


print(find_user(1), find_user(5))       # Ramesh None
print(find_age("Ramesh"))                # 21


def to_float(value: int | str) -> float:
    return float(value)


print(to_float("3.5"))                  # 3.5


# 6. Default values with hints
def connect(host: str = "localhost", port: int = 8000) -> str:
    return f"{host}:{port}"


print(connect())                        # localhost:8000


# 7. Callable: a parameter that is a function (takes int, returns int)
def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)


print(apply(lambda x: x * 10, 5))       # 50


# 8. Any: any type allowed
def show(value: Any) -> None:
    print(value)


# 9. Hints are NOT enforced at runtime
print(add("Hi ", "there"))              # Hi there  (runs, but mypy/Pylance would flag it)

# 10. Inspect the annotations
print(add.__annotations__)              # {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
