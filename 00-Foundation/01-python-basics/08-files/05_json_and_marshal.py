"""
Topic: JSON and marshal
-----------------------
JSON (JavaScript Object Notation): a TEXT format readable by every language and used by
all web APIs.

| Function              | Direction           |
|-----------------------|---------------------|
| json.dump(obj, f)     | object -> file      |
| json.load(f)          | file -> object      |
| json.dumps(obj)       | object -> str       |
| json.loads(s)         | str -> object       |

Python <-> JSON types:
dict <-> object {}, list/tuple -> array [], str <-> string, int/float <-> number,
True/False <-> true/false, None <-> null.
A set or a custom object is NOT JSON-serializable by default.

marshal: Python's internal serializer (used for .pyc files). Fast, but supports only
basic types and its format can change between Python versions. Not for app data.
Like pickle, only load marshal/pickle data that YOU created (here: files this script wrote).
For data from users or the internet, use JSON.

pickle vs json vs marshal:
| Feature        | pickle            | json                  | marshal           |
|----------------|-------------------|-----------------------|-------------------|
| Format         | binary            | text                  | binary            |
| Languages      | Python only       | any language          | Python only       |
| Custom objects | yes               | no (needs converting) | no                |
| Use for        | caching objects   | APIs, config, data    | Python internals  |
"""

import json
import marshal
from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "data" / "output"
OUT.mkdir(parents=True, exist_ok=True)
json_file = OUT / "config.json"

config = {"model": "gpt", "temperature": 0.7, "tags": ["ai", "nlp"], "debug": True, "key": None}

# 1. json.dump(): object -> file (indent makes it human-readable)
with open(json_file, "w", encoding="utf-8") as f:
    json.dump(config, f, indent=4)

# 2. json.load(): file -> object
with open(json_file, encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["tags"], loaded["debug"], loaded["key"])   # ['ai', 'nlp'] True None

# 3. json.dumps(): object -> JSON string
text = json.dumps(config)
print(text)     # {"model": "gpt", "temperature": 0.7, "tags": ["ai", "nlp"], "debug": true, "key": null}
print(json.dumps({"b": 2, "a": 1}, sort_keys=True))     # {"a": 1, "b": 2}

# 4. json.loads(): JSON string -> object (e.g. an API response body)
response = '{"user": "yogesh", "id": 7, "active": false}'
data = json.loads(response)
print(data["user"], data["active"])                     # yogesh False

# 5. Non-serializable types raise TypeError
try:
    json.dumps({"skills": {"python"}})
except TypeError as e:
    print("TypeError:", e)          # Object of type set is not JSON serializable
print(json.dumps({"skills": list({"python"})}))         # {"skills": ["python"]}

# 6. Invalid JSON raises json.JSONDecodeError
try:
    json.loads("{'single': 'quotes'}")                  # JSON needs double quotes
except json.JSONDecodeError as e:
    print("JSONDecodeError:", e.msg)

# 7. marshal: dumps/loads and dump/load like pickle, only basic types
m_bytes = marshal.dumps([1, 2.5, "three", {"k": (4, 5)}])
print(marshal.loads(m_bytes))       # [1, 2.5, 'three', {'k': (4, 5)}]

with open(OUT / "data.marshal", "wb") as f:
    marshal.dump({"x": 10}, f)
with open(OUT / "data.marshal", "rb") as f:
    print(marshal.load(f))          # {'x': 10}
