"""
Topic: collections.namedtuple
-----------------------------
A tuple whose fields have NAMES, so you write p.x instead of p[0].
Immutable, lightweight (same memory as a tuple), still supports indexing and unpacking.

    Point = namedtuple("Point", ["x", "y"])
    p = Point(3, 4)

Modern alternatives: typing.NamedTuple (with type hints) or @dataclass(frozen=True).
"""

from collections import namedtuple
from typing import NamedTuple

# 1. Create a namedtuple type and an instance
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p)                        # Point(x=3, y=4)
print(p.x, p.y)                 # 3 4
print(p[0], p[1])               # 3 4   (still a tuple)

# 2. Unpacking and immutability
x, y = p
print(x + y)                    # 7
try:
    p.x = 10
except AttributeError as e:
    print("Error:", e)          # Error: can't set attribute

# 3. Field names as a string, and defaults
Student = namedtuple("Student", "name roll marks", defaults=[0])
s = Student("Rajesh", 1)
print(s)                        # Student(name='Rajesh', roll=1, marks=0)

# 4. Useful methods
print(s._asdict())              # {'name': 'Rajesh', 'roll': 1, 'marks': 0}
s2 = s._replace(marks=88)       # returns a NEW tuple
print(s2)                       # Student(name='Rajesh', roll=1, marks=88)
print(Student._fields)          # ('name', 'roll', 'marks')
print(Student._make(["Ram", 2, 75]))   # Student(name='Ram', roll=2, marks=75)

# 5. Readable code: compare index access vs named access
rows = [("Suresh", 91), ("Yogesh", 78)]
Result = namedtuple("Result", "name score")
results = [Result(*r) for r in rows]
best = max(results, key=lambda r: r.score)
print(best.name, best.score)    # Suresh 91


# 6. typing.NamedTuple: same thing with type hints and class syntax
class Prediction(NamedTuple):
    label: str
    confidence: float = 1.0


pred = Prediction("cat", 0.93)
print(pred, pred.label)         # Prediction(label='cat', confidence=0.93) cat
