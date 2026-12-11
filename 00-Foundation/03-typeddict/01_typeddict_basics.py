"""
Topic: TypedDict Basics
-----------------------
A TypedDict describes a dict with FIXED keys and a type for each value.

    class Student(TypedDict):
        name: str
        roll: int

- Create it like a normal dict literal; the type annotation tells the editor its shape.
- At runtime it is a plain dict: no validation, no conversion, no extra cost.
- Type errors (wrong key, wrong type, missing key) are shown by your editor / mypy.
"""

from typing import TypedDict


# 1. Class syntax
class Student(TypedDict):
    name: str
    roll: int
    marks: list[int]


s: Student = {"name": "Rajesh", "roll": 1, "marks": [80, 90]}
print(s["name"], sum(s["marks"]))       # Rajesh 170

# 2. It is a normal dict at runtime
print(type(s))                          # <class 'dict'>
print(isinstance(s, dict))              # True
s["marks"].append(75)                   # all dict operations work
print(s.keys())                         # dict_keys(['name', 'roll', 'marks'])

# 3. Functional syntax: needed when a key isn't a valid Python name
Point = TypedDict("Point", {"x": int, "y": int, "z-index": int})
p: Point = {"x": 1, "y": 2, "z-index": 0}
print(p["z-index"])                     # 0

# 4. NO runtime validation: this runs, only the editor/mypy shows errors
#    (wrong types for name and roll, missing "marks")
bad: Student = {"name": 123, "roll": "one"}     # type: ignore
print(bad)                              # {'name': 123, 'roll': 'one'}

# Editor errors you would see (not at runtime):
# s["age"]                 -> "age" is not a defined key in "Student"
# s["roll"] = "two"        -> "str" is not assignable to "int"


# 5. Using a TypedDict in function signatures
def average(student: Student) -> float:
    return sum(student["marks"]) / len(student["marks"])


print(round(average(s), 2))             # 81.67

# 6. A list of TypedDicts: typical for JSON rows
students: list[Student] = [
    {"name": "Ramesh", "roll": 2, "marks": [70, 60]},
    {"name": "Suresh", "roll": 3, "marks": [95, 88]},
]
topper = max(students, key=average)
print(topper["name"])                   # Suresh

# 7. Introspection: read the declared shape
print(Student.__annotations__)          # {'name': <class 'str'>, 'roll': <class 'int'>, 'marks': list[int]}
print(sorted(Student.__required_keys__))   # ['marks', 'name', 'roll']

# 8. Calling the class just builds a plain dict; isinstance() checks are NOT allowed
print(Student(name="Ram", roll=4, marks=[]))   # {'name': 'Ram', 'roll': 4, 'marks': []}
# isinstance(s, Student)   -> TypeError: TypedDict does not support instance and class checks
try:
    isinstance(s, Student)
except TypeError as e:
    print("Error:", e)                  # Error: TypedDict does not support instance and class checks
