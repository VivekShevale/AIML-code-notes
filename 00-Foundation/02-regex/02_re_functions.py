r"""
Topic: re Module Functions
--------------------------
| Function                        | Returns                              | Use for                        |
|---------------------------------|--------------------------------------|--------------------------------|
| re.search(p, s)                 | first Match anywhere, or None        | "does it contain...?"          |
| re.match(p, s)                  | Match only at the START, or None     | "does it begin with...?"       |
| re.fullmatch(p, s)              | Match only if WHOLE string matches   | validation (email, phone)      |
| re.findall(p, s)                | list of all matched strings          | extract every match            |
| re.finditer(p, s)               | iterator of Match objects            | matches + positions, big text  |
| re.sub(p, repl, s)              | new string with replacements         | replace / clean text           |
| re.subn(p, repl, s)             | (new string, number of replacements) | replace + count                |
| re.split(p, s)                  | list split on the pattern            | split on many separators       |
| re.compile(p)                   | Pattern object (reusable)            | same pattern used many times   |
| re.escape(s)                    | string with special chars escaped    | user input inside a pattern    |
"""

import re

text = "Python 3.12 released in 2023; Python 3.13 in 2024."

# 1. search: first match anywhere
print(re.search(r"\d{4}", text).group())        # 2023

# 2. match: only at the beginning
print(re.match(r"Python", text))                # <re.Match object; span=(0, 6), match='Python'>
print(re.match(r"\d{4}", text))                 # None (string does not START with digits)

# 3. fullmatch: entire string must match (best for validation)
print(bool(re.fullmatch(r"\d{6}", "380015")))   # True
print(bool(re.fullmatch(r"\d{6}", "380015x")))  # False

# 4. findall: all matches as strings
print(re.findall(r"\d{4}", text))               # ['2023', '2024']
# With ONE group, findall returns only the group
print(re.findall(r"Python (\d\.\d+)", text))    # ['3.12', '3.13']
# With MANY groups, it returns tuples
print(re.findall(r"(\d)\.(\d+)", text))         # [('3', '12'), ('3', '13')]

# 5. finditer: Match objects with positions
for m in re.finditer(r"\d{4}", text):
    print(m.group(), m.span())
# 2023 (24, 28)
# 2024 (45, 49)

# 6. sub: replace
print(re.sub(r"\d{4}", "YEAR", text))
# Python 3.12 released in YEAR; Python 3.13 in YEAR.
print(re.sub(r"\s+", " ", "too    many     spaces"))   # too many spaces
print(re.sub(r"\d", "#", "pin 1234", count=2))         # pin ##34  (only first 2)

# sub with a function: repl receives each Match
print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "3 apples, 5 mangoes"))
# 6 apples, 10 mangoes

# sub with group references \1 \2: swap "first last" -> "last, first"
print(re.sub(r"(\w+) (\w+)", r"\2, \1", "Ramesh Kumar"))   # Kumar, Rajesh

# 7. subn: replace and count
print(re.subn(r"Python", "Py", text))
# ('Py 3.12 released in 2023; Py 3.13 in 2024.', 2)

# 8. split: on multiple separators
print(re.split(r"[,;\s]+", "a, b;c   d"))          # ['a', 'b', 'c', 'd']
print(re.split(r"(\d)", "a1b2c"))                 # ['a', '1', 'b', '2', 'c'] (group keeps separators)

# 9. compile: build once, reuse (faster + cleaner when used repeatedly)
year = re.compile(r"\b(19|20)\d{2}\b")
print(year.findall("1999, 2024, 3000"))           # ['19', '20'] (returns the group!)
print([m.group() for m in year.finditer("1999, 2024, 3000")])   # ['1999', '2024']

# 10. escape: treat user input literally
user_input = "3.12"
print(re.findall(user_input, "3.12 and 3912"))             # ['3.12', '3912']  ('.' = any char)
print(re.findall(re.escape(user_input), "3.12 and 3912"))  # ['3.12']
print(re.escape("a+b(c)"))                                 # a\+b\(c\)

# 11. Match object methods
m = re.search(r"(\w+)@(\w+)\.com", "mail: rajesh@gmail.com")
print(m.group())        # rajesh@gmail.com   (whole match = group(0))
print(m.group(1))       # rajesh
print(m.group(2))       # gmail
print(m.groups())       # ('rajesh', 'gmail')
print(m.span(1))        # (6, 11)
