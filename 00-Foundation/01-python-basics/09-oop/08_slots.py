"""
Topic: __slots__
----------------
Normally every object stores its attributes in a per-object dict (obj.__dict__).
That is flexible (you can add any attribute at any time) but costs memory.

__slots__ declares a FIXED list of attribute names:

    class Point:
        __slots__ = ("x", "y")

| Normal class                    | Class with __slots__                     |
|---------------------------------|------------------------------------------|
| has obj.__dict__                | no __dict__                              |
| can add new attributes anytime  | only the listed attributes (else AttributeError) |
| more memory per object          | less memory per object                   |
| slightly slower attribute access| slightly faster attribute access         |

Use it when you create MANY small objects (millions of points, tokens, records).
Memory numbers below vary by Python version and platform.
"""

import sys
import tracemalloc
from dataclasses import dataclass


# 1. Normal class vs slotted class
class PointDict:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class PointSlots:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


p1 = PointDict(1, 2)
p2 = PointSlots(1, 2)
print(p1.x, p2.x)                       # 1 1

# 2. Normal objects have a __dict__; slotted objects don't
print(p1.__dict__)                      # {'x': 1, 'y': 2}
print(hasattr(p2, "__dict__"))          # False

# 3. Adding a new attribute
p1.z = 3                                # fine
print(p1.z)                             # 3
try:
    p2.z = 3
except AttributeError as e:
    print("Error:", e)                  # Error: 'PointSlots' object has no attribute 'z'

# 4. Size of ONE object (the __dict__ of the normal object is counted separately)
print(sys.getsizeof(p1) + sys.getsizeof(p1.__dict__))   # e.g. 352  (p1 also has z now)
print(sys.getsizeof(p2))                                # e.g. 48


# 5. Memory for MANY objects, measured with tracemalloc
def measure(cls, n=100_000):
    tracemalloc.start()
    objs = [cls(i, i) for i in range(n)]
    current, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del objs
    return current / 1024 / 1024


normal_mb = measure(PointDict)
slots_mb = measure(PointSlots)
print(f"Normal: {normal_mb:.1f} MB, slots: {slots_mb:.1f} MB")   # e.g. Normal: 13.0 MB, slots: 8.4 MB
print(f"Saved about {100 * (1 - slots_mb / normal_mb):.0f}%")      # e.g. Saved about 35%


# 6. Inheritance caveat: a child WITHOUT __slots__ gets a __dict__ again
class Point3D(PointSlots):
    pass                                # no __slots__ here


class Point3DSlots(PointSlots):
    __slots__ = ("z",)                  # list ONLY the new attributes


a = Point3D(1, 2)
a.anything = "allowed"                  # __dict__ is back, savings lost
print(hasattr(a, "__dict__"))           # True
b = Point3DSlots(1, 2)
b.z = 3
print(hasattr(b, "__dict__"), b.z)      # False 3


# 7. Class attributes and default values
class Config:
    __slots__ = ("model", "temperature")
    VERSION = "1.0"                     # class attribute: fine, not stored per object

    def __init__(self, model, temperature=0.7):   # defaults go in __init__, not in __slots__
        self.model = model
        self.temperature = temperature


c = Config("claude-sonnet-5-5")
print(c.model, c.temperature, Config.VERSION)   # claude-sonnet-5-5 0.7 1.0


# 8. Easiest way: dataclass(slots=True)  (Python 3.10+)
@dataclass(slots=True)
class Token:
    text: str
    position: int


t = Token("hello", 0)
print(t)                                # Token(text='hello', position=0)
print(Token.__slots__)                  # ('text', 'position')
try:
    t.score = 0.9
except AttributeError as e:
    print("Error:", e)                  # Error: 'Token' object has no attribute 'score'
