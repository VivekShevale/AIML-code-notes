"""
Topic: Search Methods
---------------------
| Method                        | Returns                                          |
|-------------------------------|--------------------------------------------------|
| find(sub, start, end)         | first index of sub, or -1                        |
| rfind(sub)                    | last index of sub, or -1                         |
| index(sub)                    | first index, raises ValueError if not found      |
| rindex(sub)                   | last index, raises ValueError if not found       |
| count(sub)                    | number of non-overlapping occurrences            |
| startswith(prefix)            | True / False (prefix can be a tuple)             |
| endswith(suffix)              | True / False (suffix can be a tuple)             |
"""

s = "banana bandana"

# 1. find() / rfind()
print(s.find("an"))         # 1
print(s.rfind("an"))        # 11
print(s.find("xyz"))        # -1
print(s.find("an", 4))      # 8   (search starting from index 4)

# 2. index() / rindex()
print(s.index("ban"))       # 0
print(s.rindex("ban"))      # 7
try:
    s.index("xyz")
except ValueError as e:
    print("Error:", e)      # Error: substring not found

# 3. count()
print(s.count("a"))         # 6
print(s.count("an"))        # 4
print(s.count("a", 0, 6))   # 3   (only within index 0-5)

# 4. startswith() / endswith()
file = "report.pdf"
print(file.startswith("rep"))               # True
print(file.endswith(".pdf"))                # True
print(file.endswith((".jpg", ".png")))      # False (tuple = any of these)

# 5. Practical: find every position of a substring
text = "a-b-c-d"
pos = text.find("-")
while pos != -1:
    print("dash at", pos)   # dash at 1 / 3 / 5
    pos = text.find("-", pos + 1)
