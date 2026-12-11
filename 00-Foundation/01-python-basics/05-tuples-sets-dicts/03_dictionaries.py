"""
Topic: Dictionaries
-------------------
A dict stores KEY: VALUE pairs. Syntax: {key1: value1, key2: value2}

- Keys must be unique and hashable (str, int, tuple...). Values can be anything.
- Ordered by insertion (Python 3.7+), mutable.
- Fast lookup by key.
"""

# 1. Creating dictionaries
student = {"name": "Rajesh", "age": 21, "branch": "CSE"}
empty = {}
d2 = dict(city="Pune", pin=411001)
d3 = dict([("a", 1), ("b", 2)])     # from a list of pairs
print(student)                      # {'name': 'Rajesh', 'age': 21, 'branch': 'CSE'}
print(d2, d3)                       # {'city': 'Pune', 'pin': 411001} {'a': 1, 'b': 2}

# 2. Accessing values
print(student["name"])              # Rajesh
# print(student["phone"])           # KeyError: 'phone'
print(student.get("phone"))         # None   (no error)
print(student.get("phone", "N/A"))  # N/A    (default value)

# 3. Adding and changing
student["age"] = 22                 # change existing key
student["cgpa"] = 8.7               # add new key
print(student)

# 4. keys(), values(), items()
print(student.keys())               # dict_keys(['name', 'age', 'branch', 'cgpa'])
print(student.values())             # dict_values(['Rajesh', 22, 'CSE', 8.7])
print(student.items())              # dict_items([('name', 'Rajesh'), ...])

for key, value in student.items():
    print(f"{key} -> {value}")

# 5. update(): merge another dict (overwrites matching keys)
student.update({"age": 23, "city": "Ahmedabad"})
print(student["age"], student["city"])      # 23 Ahmedabad

# 6. Removing items
removed = student.pop("city")       # removes key, returns its value
print(removed)                      # Ahmedabad
print(student.pop("x", "missing"))  # missing (default avoids KeyError)
last = student.popitem()            # removes and returns the LAST inserted pair
print(last)                         # ('cgpa', 8.7)
del student["branch"]               # delete by key
print(student)                      # {'name': 'Rajesh', 'age': 23}

# 7. setdefault(): get value; if key is missing, insert it with the default
marks = {"math": 90}
print(marks.setdefault("math", 0))  # 90 (exists, unchanged)
print(marks.setdefault("sci", 75))  # 75 (inserted)
print(marks)                        # {'math': 90, 'sci': 75}

# 8. fromkeys(): new dict with the given keys and the same value
subjects = dict.fromkeys(["math", "sci", "eng"], 0)
print(subjects)                     # {'math': 0, 'sci': 0, 'eng': 0}

# 9. copy() and clear()
original = {"a": 1}
copied = original.copy()            # shallow copy
copied["a"] = 99
print(original, copied)             # {'a': 1} {'a': 99}
copied.clear()
print(copied)                       # {}

# 10. Membership checks keys
print("name" in student)            # True
print("Rajesh" in student.values())  # True

# 11. Nested dictionaries
college = {
    "s1": {"name": "Amit", "marks": {"math": 80, "sci": 70}},
    "s2": {"name": "Riya", "marks": {"math": 95, "sci": 88}},
}
print(college["s2"]["name"])                 # Riya
print(college["s1"]["marks"]["math"])        # 80
college["s1"]["marks"]["eng"] = 75           # add to the inner dict

for sid, info in college.items():
    total = sum(info["marks"].values())
    print(sid, info["name"], total)
# s1 Amit 225
# s2 Riya 183

# 12. Counting with a dict (common pattern)
text = "banana"
count = {}
for ch in text:
    count[ch] = count.get(ch, 0) + 1
print(count)                        # {'b': 1, 'a': 3, 'n': 2}
