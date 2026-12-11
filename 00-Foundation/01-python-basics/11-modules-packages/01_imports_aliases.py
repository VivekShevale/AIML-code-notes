"""
Topic: Imports and Aliases
--------------------------
A module is any .py file. Importing runs it once and gives access to its names.

| Syntax                         | Use as              |
|--------------------------------|---------------------|
| import math                    | math.sqrt(16)       |
| import math as m               | m.sqrt(16)          |
| from math import sqrt, pi      | sqrt(16)            |
| from math import sqrt as root  | root(16)            |
| from math import *             | sqrt(16) (avoid!)   |

Where does Python find modules? In order, the folders in sys.path:
1. the folder of the script being run, 2. PYTHONPATH, 3. standard library, 4. site-packages (pip installs).
"""

import sys

# 1. import module
import math
print(math.sqrt(16), math.pi)           # 4.0 3.141592653589793

# 2. import with alias (common conventions: np, pd, plt)
import datetime as dt
print(dt.date(2026, 12, 4))             # 2026-12-04

# 3. from module import names
from random import choice, randint
print(randint(1, 6) in range(1, 7))     # True
print(choice(["a", "b"]) in "ab")       # True

# 4. from module import name as alias
from statistics import mean as avg
print(avg([10, 20, 30]))                # 20

# 5. from module import *  -> imports all public names; avoid: unclear origin, name clashes
from string import *
print(ascii_lowercase)                  # abcdefghijklmnopqrstuvwxyz

# 6. dir(): list names inside a module
print([n for n in dir(math) if not n.startswith("_")][:8])
# ['acos', 'acosh', 'asin', 'asinh', 'atan', 'atan2', 'atanh', 'cbrt']

# 7. Module attributes
print(math.__name__)                    # math
print(dt.__file__ is not None)          # True (path of the module file)

# 8. sys.path: the module search path
for p in sys.path[:3]:
    print(p)

# 9. A module is executed only once; later imports reuse the cached one
print("math" in sys.modules)            # True

# 10. Importing inside a function (lazy import, only when needed)
def to_json(data):
    import json
    return json.dumps(data)


print(to_json({"a": 1}))                # {"a": 1}
