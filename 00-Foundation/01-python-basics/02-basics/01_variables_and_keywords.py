"""
Topic: Variables, Naming Rules and Keywords
-------------------------------------------
A variable is a NAME that refers to a value stored in memory.
Python has no declaration keyword: a variable is created the moment you assign to it.
Python is dynamically typed, so the same name can later hold a value of another type.

Naming rules (must follow, else SyntaxError):
- Only letters, digits and underscore (_)
- Cannot start with a digit           -> 1name  is invalid
- Cannot be a keyword                 -> class  is invalid
- Case-sensitive                      -> age, Age, AGE are 3 different variables

Conventions (PEP 8, should follow):
- snake_case for variables/functions  -> total_marks
- UPPER_CASE for constants            -> MAX_SIZE
- PascalCase for classes              -> StudentRecord
"""

import keyword

# 1. Creating variables
name = "Rajesh"
age = 21
cgpa = 8.7
print(name, age, cgpa)                  # Rajesh 21 8.7

# 2. Dynamic typing: same variable, new type
x = 10
print(x, type(x))                       # 10 <class 'int'>
x = "ten"
print(x, type(x))                       # ten <class 'str'>

# 3. Multiple assignment
a, b, c = 1, 2, 3                       # different values
p = q = r = 0                           # same value
print(a, b, c, p, q, r)                 # 1 2 3 0 0 0

# 4. Swapping (no temp variable needed)
a, b = b, a
print("After swap:", a, b)              # After swap: 2 1

# 5. Valid vs invalid names
_count = 5                              # valid
student_name2 = "Amit"                  # valid
# 2student = "x"                        # SyntaxError: starts with digit
# my-name = "x"                         # SyntaxError: hyphen not allowed
# for = 5                               # SyntaxError: 'for' is a keyword

# 6. Constants (just a naming convention, Python does not enforce it)
PI = 3.14159
MAX_USERS = 100

# 7. Keywords: reserved words with special meaning
print("Total keywords:", len(keyword.kwlist))   # 35
print(keyword.kwlist)
# ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class',
#  'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global',
#  'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise',
#  'return', 'try', 'while', 'with', 'yield']

print(keyword.iskeyword("class"))       # True
print(keyword.iskeyword("name"))        # False

# 8. Every variable has an identity (memory address)
print(id(name))                         # e.g. 2154853651248
