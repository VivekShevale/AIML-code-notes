"""
Topic: Generic Classes
----------------------
A generic class works with ANY type, while keeping that type known to the checker:

    class Stack(Generic[T]):
        def push(self, item: T) -> None: ...
        def pop(self) -> T: ...

    s: Stack[int] = Stack()      # this stack holds only ints

Built-in containers are already generic: list[int], dict[str, float], set[str].
Python 3.12+ shorter syntax:  class Stack[T]: ...
"""

from dataclasses import dataclass, field
from typing import Generic, TypeVar

T = TypeVar("T")
K = TypeVar("K")


# 1. A generic Stack
class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)


nums: Stack[int] = Stack()
nums.push(1)
nums.push(2)
print(nums.pop(), len(nums))            # 2 1
# nums.push("three")   -> mypy: Argument 1 to "push" of "Stack" has incompatible type "str"; expected "int"

pages = Stack[str]()                    # type can also be given at creation
pages.push("home")
print(pages.pop().upper())              # HOME


# 2. Two type parameters: a generic in-memory Repository
@dataclass
class User:
    id: int
    name: str


@dataclass
class Product:
    sku: str
    price: float


class Repository(Generic[K, T]):
    def __init__(self) -> None:
        self._data: dict[K, T] = {}

    def add(self, key: K, item: T) -> None:
        self._data[key] = item

    def get(self, key: K) -> T | None:
        return self._data.get(key)

    def all(self) -> list[T]:
        return list(self._data.values())


users: Repository[int, User] = Repository()
users.add(1, User(1, "Suresh"))
users.add(2, User(2, "Yogesh"))
print(users.get(1))                     # User(id=1, name='Suresh')
print([u.name for u in users.all()])    # ['Suresh', 'Yogesh']

products: Repository[str, Product] = Repository()
products.add("PEN-1", Product("PEN-1", 10.0))
pen = products.get("PEN-1")             # type is Product | None
print(pen.price if pen else None)       # 10.0
# products.get("PEN-1").price  -> mypy: Item "None" of "Product | None" has no attribute "price"
# products.add("BOOK", User(3, "Ram"))  -> mypy: Argument 2 to "add" of "Repository" has incompatible type "User"; expected "Product"


# 3. Generic dataclass: a typed API response wrapper
@dataclass
class Response(Generic[T]):
    ok: bool
    data: T | None = None
    errors: list[str] = field(default_factory=list)


def fetch_user(user_id: int) -> Response[User]:
    found = users.get(user_id)
    if found is None:
        return Response(ok=False, errors=[f"user {user_id} not found"])
    return Response(ok=True, data=found)


r1 = fetch_user(2)
r2 = fetch_user(9)
print(r1.ok, r1.data.name if r1.data else None)     # True Yogesh
print(r2.ok, r2.errors)                             # False ['user 9 not found']


# 4. Generic class methods that keep the type
class Cache(Generic[T]):
    def __init__(self, default: T) -> None:
        self.default = default
        self.store: dict[str, T] = {}

    def get(self, key: str) -> T:
        return self.store.get(key, self.default)


embeddings: Cache[list[float]] = Cache(default=[0.0, 0.0])
embeddings.store["hello"] = [0.12, 0.98]
print(embeddings.get("hello"), embeddings.get("missing"))   # [0.12, 0.98] [0.0, 0.0]
