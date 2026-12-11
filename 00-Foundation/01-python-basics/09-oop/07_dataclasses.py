"""
Topic: Dataclasses
------------------
@dataclass auto-generates boilerplate for classes that mainly store data:
__init__, __repr__ and __eq__ (and optionally ordering, immutability, hashing).

    from dataclasses import dataclass, field

    @dataclass(order=False, frozen=False)
    class Name:
        a: int                       # required field (type hint is mandatory)
        b: str = "x"                 # field with default (must come after required ones)
        c: list = field(default_factory=list)   # mutable default

- order=True  -> adds <, <=, >, >= (compares fields in order as a tuple)
- frozen=True -> immutable objects (assignment raises FrozenInstanceError), hashable
"""

from dataclasses import FrozenInstanceError, asdict, dataclass, field


# 1. Normal class vs dataclass
class PointOld:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"PointOld(x={self.x}, y={self.y})"


@dataclass
class Point:                            # same thing, 3 lines
    x: int
    y: int


print(PointOld(1, 2))                   # PointOld(x=1, y=2)
print(Point(1, 2))                      # Point(x=1, y=2)       (auto __repr__)
print(Point(1, 2) == Point(1, 2))       # True                  (auto __eq__)


# 2. Defaults, default_factory and methods
@dataclass
class Student:
    name: str
    roll: int
    marks: list[int] = field(default_factory=list)   # NOT marks: list = [] (shared bug)
    college: str = "ABC University"
    secret: str = field(default="", repr=False)      # hidden from repr

    def average(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0


s = Student("Suresh", 1, [80, 90], secret="abc")
print(s)                                # Student(name='Suresh', roll=1, marks=[80, 90], college='ABC University')
print(s.average())                      # 85.0
print(asdict(s))                        # converts to dict (useful for JSON)


# 3. __post_init__: runs after the generated __init__ (validation / derived fields)
@dataclass
class Product:
    name: str
    price: float
    qty: int = 1
    total: float = field(init=False)    # not a constructor argument

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("price cannot be negative")
        self.total = self.price * self.qty


print(Product("Pen", 10, 3))            # Product(name='Pen', price=10, qty=3, total=30)


# 4. order=True: comparison operators
@dataclass(order=True)
class Version:
    major: int
    minor: int


print(Version(1, 2) < Version(1, 10))   # True  (compares (1, 2) < (1, 10))
print(sorted([Version(2, 0), Version(1, 5)]))   # [Version(major=1, minor=5), Version(major=2, minor=0)]


# 5. frozen=True: immutable
@dataclass(frozen=True)
class Config:
    model: str
    temperature: float = 0.7


cfg = Config("gpt")
try:
    cfg.temperature = 1.0
except FrozenInstanceError as e:
    print("Error:", e)                  # Error: cannot assign to field 'temperature'
print({cfg: "ok"})                      # frozen -> hashable, usable as dict key / in sets
