"""
Topic: StrEnum, IntEnum, Flag and IntFlag
-----------------------------------------
| Type      | Members are also...  | Example use                         |
|-----------|----------------------|-------------------------------------|
| StrEnum   | str  (Python 3.11+)  | roles, model names, JSON/API values |
| IntEnum   | int                  | HTTP status, priority levels        |
| Flag      | combinable bits      | permissions: READ | WRITE           |
| IntFlag   | combinable bits + int| file modes, bit masks               |

StrEnum/IntEnum members compare EQUAL to plain strings/ints, plain Enum members do not.
Flag members combine with | (or), & (and), ~ (not) and support `in`.
"""

from enum import Enum, Flag, IntEnum, IntFlag, StrEnum, auto


# 1. StrEnum: members ARE strings
class Role(StrEnum):
    SYSTEM = auto()             # auto() in StrEnum -> lowercase name
    USER = auto()
    ASSISTANT = auto()


print(Role.USER)                # user
print(Role.USER == "user")      # True   (works like a str)
print(Role.USER.upper())        # USER   (str methods available)
print(f"role={Role.ASSISTANT}") # role=assistant
print(Role("system"))           # system   (lookup from a raw string)


class PlainRole(Enum):
    USER = "user"


print(PlainRole.USER == "user") # False  (plain Enum is never equal to a str)


# 2. IntEnum: members ARE ints
class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


print(Priority.HIGH > Priority.LOW)     # True
print(Priority.MEDIUM == 2)             # True
print(Priority.HIGH + 1)                # 4
tasks = [("deploy", Priority.HIGH), ("docs", Priority.LOW), ("tests", Priority.MEDIUM)]
print([t for t, _ in sorted(tasks, key=lambda x: x[1], reverse=True)])   # ['deploy', 'tests', 'docs']


class HttpStatus(IntEnum):
    OK = 200
    NOT_FOUND = 404


status_code = 404               # e.g. response.status_code
print(HttpStatus(status_code).name)     # NOT_FOUND


# 3. Flag: combine members with |
class Permission(Flag):
    READ = auto()               # 1
    WRITE = auto()              # 2
    DELETE = auto()             # 4


editor = Permission.READ | Permission.WRITE
print(editor)                   # Permission.READ|WRITE
print(Permission.WRITE in editor)       # True
print(Permission.DELETE in editor)      # False
print(bool(editor & Permission.READ))   # True   (& keeps only the common bits)

admin = Permission.READ | Permission.WRITE | Permission.DELETE
print(list(admin))              # [<Permission.READ: 1>, <Permission.WRITE: 2>, <Permission.DELETE: 4>]
print(admin & ~Permission.DELETE)       # Permission.READ|WRITE   (remove a permission)

no_access = Permission(0)
print(bool(no_access))          # False


def can_delete(perms: Permission) -> bool:
    return Permission.DELETE in perms


print(can_delete(editor), can_delete(admin))    # False True


# 4. IntFlag: flags that are also ints (Unix-style permissions)
class Mode(IntFlag):
    R = 4
    W = 2
    X = 1


mode = Mode.R | Mode.W
print(int(mode), mode == 6)     # 6 True
print(Mode(7))                  # 7       (IntFlag prints as a plain int)
print(Mode(7).name)             # R|W|X
print(Mode.X in Mode(5))        # True   (5 = R + X)
