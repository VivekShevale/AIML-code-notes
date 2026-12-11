"""
Topic: Literal, Final, TypeAlias and @overload
----------------------------------------------
| Tool       | Example                              | Meaning                                    |
|------------|--------------------------------------|--------------------------------------------|
| Literal    | mode: Literal["train", "eval"]       | only these exact values are allowed        |
| Final      | MAX_TOKENS: Final = 4096             | constant: must not be reassigned           |
| TypeAlias  | Vector: TypeAlias = list[float]      | a readable name for a (long) type          |
| @overload  | several signatures, one implementation | return type depends on the argument types |

Python 3.12+: `type Vector = list[float]` replaces TypeAlias.
All checked by mypy/Pylance; nothing is enforced at runtime.
"""

from typing import Final, Literal, TypeAlias, get_args, overload

# 1. Literal: restrict a value to a fixed set of options
Role = Literal["system", "user", "assistant"]


def message(role: Role, content: str) -> dict[str, str]:
    return {"role": role, "content": content}


print(message("user", "Hi"))            # {'role': 'user', 'content': 'Hi'}
# message("admin", "Hi")   -> mypy: Argument 1 to "message" has incompatible type "Literal['admin']"; expected "Literal['system', 'user', 'assistant']"

# get_args lets you reuse the options at runtime (e.g. for manual validation)
print(get_args(Role))                   # ('system', 'user', 'assistant')


def safe_message(role: str, content: str) -> dict[str, str]:
    if role not in get_args(Role):
        raise ValueError(f"role must be one of {get_args(Role)}")
    return {"role": role, "content": content}


try:
    safe_message("admin", "x")
except ValueError as e:
    print("Error:", e)                  # Error: role must be one of ('system', 'user', 'assistant')

# 2. Final: constants
MAX_TOKENS: Final = 4096
DEFAULT_MODEL: Final[str] = "claude-sonnet-5-5"
print(MAX_TOKENS, DEFAULT_MODEL)        # 4096 claude-sonnet-5-5
# MAX_TOKENS = 100   -> mypy: Cannot assign to final name "MAX_TOKENS"   (runtime would allow it!)

# 3. TypeAlias: name complex types once, reuse everywhere
Vector: TypeAlias = list[float]
Embeddings: TypeAlias = dict[str, Vector]
Matrix: TypeAlias = list[list[float]]


def cosine_ready(store: Embeddings) -> list[str]:
    return [word for word, vec in store.items() if len(vec) == 3]


store: Embeddings = {"cat": [0.1, 0.2, 0.3], "dog": [0.4, 0.5]}
print(cosine_ready(store))              # ['cat']

identity: Matrix = [[1.0, 0.0], [0.0, 1.0]]
print(identity[1])                      # [0.0, 1.0]


# 4. @overload: the return type depends on the argument type
@overload
def parse(value: str) -> int: ...
@overload
def parse(value: list[str]) -> list[int]: ...


def parse(value: str | list[str]) -> int | list[int]:     # the real implementation
    if isinstance(value, str):
        return int(value)
    return [int(v) for v in value]


one = parse("42")                       # checker knows: int
many = parse(["1", "2", "3"])           # checker knows: list[int]
print(one + 1, sum(many))               # 43 6
# parse("42").append(1)  -> mypy: "int" has no attribute "append"


# 5. @overload with Literal: different return types for different flags
@overload
def load(path: str, as_text: Literal[True]) -> str: ...
@overload
def load(path: str, as_text: Literal[False]) -> bytes: ...


def load(path: str, as_text: bool) -> str | bytes:
    data = b"hello notes"               # pretend we read the file
    return data.decode() if as_text else data


print(load("notes.txt", as_text=True).upper())    # HELLO NOTES
print(load("notes.bin", as_text=False)[:5])       # b'hello'
