"""
Topic: Optional Keys (total, Required, NotRequired)
---------------------------------------------------
By default every key in a TypedDict is REQUIRED (total=True).

| Syntax                              | Effect                                   |
|-------------------------------------|------------------------------------------|
| class X(TypedDict, total=False)     | ALL keys optional                        |
| key: NotRequired[type]              | only this key optional (in a total=True) |
| key: Required[type]                 | only this key required (in total=False)  |

Required / NotRequired: Python 3.11+ (older versions: from typing_extensions import ...).
"Optional key" (may be missing) is NOT the same as Optional[type] (key present, value may be None).
Read optional keys with .get() to avoid KeyError.
"""

from typing import NotRequired, Optional, Required, TypedDict


# 1. total=False: every key optional
class SearchFilters(TypedDict, total=False):
    city: str
    min_price: int
    max_price: int


f1: SearchFilters = {}
f2: SearchFilters = {"city": "Pune", "max_price": 5000}
print(f1, f2)                               # {} {'city': 'Pune', 'max_price': 5000}
print(f2.get("min_price", 0))               # 0
print(sorted(SearchFilters.__optional_keys__))   # ['city', 'max_price', 'min_price']


# 2. NotRequired: mostly required, a few optional
class Message(TypedDict):
    role: str
    content: str
    name: NotRequired[str]                  # may be missing


m1: Message = {"role": "user", "content": "Hi"}
m2: Message = {"role": "user", "content": "Hi", "name": "Ramesh"}
for m in (m1, m2):
    print(m.get("name", "anonymous"))
# anonymous
# Ramesh


# 3. Required: mostly optional, a few required
class LLMOptions(TypedDict, total=False):
    model: Required[str]                    # must be present
    temperature: float
    max_tokens: int


opts: LLMOptions = {"model": "claude-sonnet-5-5", "max_tokens": 512}
print(sorted(LLMOptions.__required_keys__))     # ['model']
print(sorted(LLMOptions.__optional_keys__))     # ['max_tokens', 'temperature']


# 4. Optional key vs Optional value
class Profile(TypedDict):
    phone: Optional[str]                    # key MUST exist, value can be None
    email: NotRequired[str]                 # key can be missing


ok1: Profile = {"phone": None}              # valid
# ok2: Profile = {}                         # editor error: "phone" is required
print(ok1)                                  # {'phone': None}


# 5. Merging defaults with user options (common pattern)
DEFAULTS: LLMOptions = {"model": "claude-haiku-5-5", "temperature": 0.7, "max_tokens": 256}
user_opts: LLMOptions = {"model": "claude-opus-5-5", "temperature": 0.2}
final: LLMOptions = {**DEFAULTS, **user_opts}
print(final)
# {'model': 'claude-opus-5-5', 'temperature': 0.2, 'max_tokens': 256}
