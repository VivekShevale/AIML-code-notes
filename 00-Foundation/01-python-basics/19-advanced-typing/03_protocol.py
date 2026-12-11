"""
Topic: Protocol (Structural Typing)
-----------------------------------
A Protocol describes WHAT an object must be able to do (its methods/attributes).
Any class that has those methods matches it, WITHOUT inheriting from it.
This is "duck typing" ("if it walks like a duck...") that the type checker can verify.

    class Embedder(Protocol):
        def embed(self, text: str) -> list[float]: ...

    def index(e: Embedder): ...      # accepts ANY object with a matching embed()

| | abc.ABC (nominal)             | typing.Protocol (structural)                |
|---|-------------------------------|---------------------------------------------|
| Must inherit?       | yes         | no                                          |
| Runtime check       | instantiation fails if methods missing | only with @runtime_checkable + isinstance |
| Typical use         | your own class hierarchy | accept third-party objects that look right |
"""

from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


# 1. Define a Protocol
class Embedder(Protocol):
    def embed(self, text: str) -> list[float]: ...


# 2. Two unrelated classes: neither inherits from Embedder
class FakeEmbedder:
    def embed(self, text: str) -> list[float]:
        return [float(len(text)), 0.5]


class CharCountEmbedder:
    def embed(self, text: str) -> list[float]:
        return [float(text.count(c)) for c in "aeiou"]


class Tokenizer:                        # has NO embed() method
    def tokenize(self, text: str) -> list[str]:
        return text.split()


def build_index(embedder: Embedder, docs: list[str]) -> dict[str, list[float]]:
    return {d: embedder.embed(d) for d in docs}


print(build_index(FakeEmbedder(), ["hi", "hello"]))
# {'hi': [2.0, 0.5], 'hello': [5.0, 0.5]}
print(build_index(CharCountEmbedder(), ["banana"]))
# {'banana': [3.0, 0.0, 0.0, 0.0, 0.0]}
# build_index(Tokenizer(), ["x"])
#   -> mypy: Argument 1 has incompatible type "Tokenizer"; expected "Embedder"
#            note: "Tokenizer" is missing following "Embedder" protocol member: embed


# 3. Protocols with attributes
class Named(Protocol):
    name: str


class Student:
    def __init__(self, name: str) -> None:
        self.name = name


class Dog:
    def __init__(self, name: str) -> None:
        self.name = name


def greet(x: Named) -> str:
    return f"Hello, {x.name}"


print(greet(Student("Rajesh")), "|", greet(Dog("Tommy")))   # Hello, Rajesh | Hello, Tommy


# 4. @runtime_checkable allows isinstance() checks (checks method NAMES only, not signatures)
@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...


class DBConnection:
    def close(self) -> None:
        print("  connection closed")


for obj in [DBConnection(), open(__file__), "a string"]:
    if isinstance(obj, Closeable):
        print(type(obj).__name__, "is Closeable")
        obj.close()
    else:
        print(type(obj).__name__, "is not Closeable")
# DBConnection is Closeable
#   connection closed
# TextIOWrapper is Closeable
# str is not Closeable


# 5. The same idea with an ABC: classes MUST inherit
class BaseEmbedder(ABC):
    @abstractmethod
    def embed(self, text: str) -> list[float]: ...


class ABCEmbedder(BaseEmbedder):
    def embed(self, text: str) -> list[float]:
        return [1.0]


print(isinstance(ABCEmbedder(), BaseEmbedder))      # True
print(isinstance(FakeEmbedder(), BaseEmbedder))     # False  (has embed() but doesn't inherit)


# 6. Protocols for "anything with __len__" style interfaces (like collections.abc.Sized)
class HasLen(Protocol):
    def __len__(self) -> int: ...


def longest(items: list[HasLen]) -> int:
    return max(len(x) for x in items)


print(longest(["ram", [1, 2, 3, 4], {"a": 1}]))     # 4
