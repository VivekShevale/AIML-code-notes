"""
Topic: Enum Basics
------------------
An Enum is a class whose attributes are a FIXED set of named constants (members).

    from enum import Enum

    class Color(Enum):
        RED = 1
        GREEN = 2
        BLUE = 3

| Code              | Result                      |
|-------------------|-----------------------------|
| Color.RED         | <Color.RED: 1>  (a member)  |
| Color.RED.name    | 'RED'                       |
| Color.RED.value   | 1                           |
| Color(1)          | Color.RED   (by value)      |
| Color["RED"]      | Color.RED   (by name)       |
| list(Color)       | all members, in order       |

Members are singletons: compare them with `is` (== also works).
Members cannot be changed or added after the class is defined.
"""

from enum import Enum


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


# 1. Accessing members
print(Color.RED)                # Color.RED
print(repr(Color.RED))          # <Color.RED: 1>
print(Color.RED.name)           # RED
print(Color.RED.value)          # 1
print(type(Color.RED))          # <enum 'Color'>

# 2. Iteration and length
for c in Color:
    print(c.name, c.value, end=" | ")   # RED 1 | GREEN 2 | BLUE 3 |
print()
print(len(Color))               # 3
print([c.name for c in Color])  # ['RED', 'GREEN', 'BLUE']

# 3. Lookup by value and by name
print(Color(2))                 # Color.GREEN
print(Color["BLUE"])            # Color.BLUE
print(getattr(Color, "RED"))    # Color.RED
try:
    Color(9)
except ValueError as e:
    print("Error:", e)          # Error: 9 is not a valid Color
try:
    Color["PINK"]
except KeyError as e:
    print("Error:", e)          # Error: 'PINK'

# 4. Membership
print(Color.RED in Color)       # True
print(Color.__members__.keys()) # dict_keys(['RED', 'GREEN', 'BLUE'])
print("RED" in Color.__members__)   # True   (check if a NAME exists)

# 5. Comparison: identity and equality
selected = Color.GREEN
print(selected is Color.GREEN)  # True   (recommended)
print(selected == Color.GREEN)  # True
print(Color.RED == 1)           # False  (an Enum member is NOT equal to its raw value)
print(Color.RED.value == 1)     # True

# 6. Members are read-only
try:
    Color.RED = 10
except AttributeError as e:
    print("Error:", e)          # Error: cannot reassign member 'RED'

# 7. Enums vs plain constants
# Plain constants: just names for values, any typo or wrong value slips through
STATUS_ACTIVE = "active"
STATUS_BLOCKED = "blocked"
user_status = "actve"           # typo: no error, silently wrong
print(user_status == STATUS_ACTIVE)     # False (bug goes unnoticed)


class Status(Enum):
    ACTIVE = "active"
    BLOCKED = "blocked"


try:
    Status("actve")             # invalid value is rejected immediately
except ValueError as e:
    print("Error:", e)          # Error: 'actve' is not a valid Status
# Status.ACTVE -> AttributeError, and your editor flags it before you run


# 8. Using enums in functions
def paint(color: Color) -> str:
    return f"Painting in {color.name.lower()}"


print(paint(Color.BLUE))        # Painting in blue
