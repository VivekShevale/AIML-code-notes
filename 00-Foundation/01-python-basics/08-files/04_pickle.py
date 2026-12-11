"""
Topic: Pickle (Serialization)
-----------------------------
Serialization  : converting a Python object -> bytes (to save in a file or send over a network)
Deserialization: bytes -> the original Python object

pickle works with almost ANY Python object (dict, list, class instances, sets...).

| Function            | Direction          | Works with   |
|---------------------|--------------------|--------------|
| pickle.dump(obj, f) | object -> file     | file ('wb')  |
| pickle.load(f)      | file -> object     | file ('rb')  |
| pickle.dumps(obj)   | object -> bytes    | memory       |
| pickle.loads(b)     | bytes -> object    | memory       |

Warning: never unpickle data from an untrusted source; it can run arbitrary code.
Pickle files are Python-only. Use JSON to share data with other languages.
"""

import pickle
from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "data" / "output"
OUT.mkdir(parents=True, exist_ok=True)
pkl_file = OUT / "students.pkl"

students = [
    {"name": "Yogesh", "marks": 88, "skills": {"python", "ml"}},
    {"name": "Amit", "marks": 76, "skills": {"java"}},
]

# 1. dump(): object -> file
with open(pkl_file, "wb") as f:
    pickle.dump(students, f)
print("Saved to", pkl_file.name)                # Saved to students.pkl

# 2. load(): file -> object
with open(pkl_file, "rb") as f:
    loaded = pickle.load(f)
print(loaded[0]["name"], loaded[0]["skills"])   # Yogesh {'python', 'ml'} (set order may vary)
print(loaded == students)                       # True

# 3. dumps(): object -> bytes (in memory)
data_bytes = pickle.dumps({"a": 1, "b": (2, 3)})
print(type(data_bytes))                         # <class 'bytes'>

# 4. loads(): bytes -> object
print(pickle.loads(data_bytes))                 # {'a': 1, 'b': (2, 3)}


# 5. Pickling a custom class object
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


s = pickle.loads(pickle.dumps(Student("Priya", 92)))
print(s.name, s.marks)                          # Priya 92

# 6. Storing several objects in one file and reading until the end
with open(pkl_file, "wb") as f:
    for record in students:
        pickle.dump(record, f)

with open(pkl_file, "rb") as f:
    while True:
        try:
            print(pickle.load(f)["name"])       # Yogesh, then Amit
        except EOFError:                        # raised when there is nothing left
            break
