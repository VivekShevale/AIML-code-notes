"""
Topic: auto(), Aliases and @unique
----------------------------------
auto()   : let Python pick the value (1, 2, 3... for Enum; lowercase name for StrEnum).
Alias    : two names with the SAME value. The second name becomes an alias of the first.
@unique  : decorator that forbids aliases (raises ValueError if values repeat).

| Situation                        | Use                         |
|----------------------------------|-----------------------------|
| Values don't matter              | auto()                      |
| Several names mean the same thing| alias (same value)          |
| Every value must be distinct     | @unique                     |
"""

from enum import Enum, auto, unique


# 1. auto(): values generated for you
class Day(Enum):
    MON = auto()
    TUE = auto()
    WED = auto()


print([(d.name, d.value) for d in Day])     # [('MON', 1), ('TUE', 2), ('WED', 3)]


# 2. Custom auto() values with _generate_next_value_
class Direction(Enum):
    @staticmethod
    def _generate_next_value_(name, start, count, last_values):
        return name.lower()                 # value = lowercase name

    NORTH = auto()
    SOUTH = auto()


print(Direction.NORTH.value)                # north


# 3. Aliases: same value -> second name points to the first member
class Status(Enum):
    ACTIVE = 1
    RUNNING = 1                             # alias of ACTIVE
    STOPPED = 2


print(Status.RUNNING)                       # Status.ACTIVE
print(Status.RUNNING is Status.ACTIVE)      # True
print(list(Status))                         # [<Status.ACTIVE: 1>, <Status.STOPPED: 2>]  (aliases skipped)
print(list(Status.__members__))             # ['ACTIVE', 'RUNNING', 'STOPPED']  (aliases included)

# Find which names are aliases
aliases = [name for name, member in Status.__members__.items() if member.name != name]
print(aliases)                              # ['RUNNING']

# 4. @unique: forbid duplicate values
try:
    @unique
    class Grade(Enum):
        A = 1
        B = 2
        C = 2                               # duplicate value
except ValueError as e:
    print("Error:", e)                      # Error: duplicate values found in <enum 'Grade'>: C -> B


# 5. auto() mixed with explicit values: continues from the last number
class Level(Enum):
    LOW = 10
    MEDIUM = auto()
    HIGH = auto()


print([lv.value for lv in Level])           # [10, 11, 12]
