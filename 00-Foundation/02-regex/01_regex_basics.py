r"""
Topic: Regex Basics
-------------------
A regular expression (regex) is a mini-language to describe a text PATTERN.
Python uses the built-in `re` module.

Why raw strings r"..."?
- In normal strings "\b" means backspace and "\n" means newline.
- Regex uses backslashes a lot (\d, \b, \s), so always write patterns as raw strings:
  r"\d+"  instead of  "\\d+"

Basic flow:
    match = re.search(pattern, text)     # find the first match
    if match:                            # None if not found
        match.group()                    # the matched text
"""

import re

text = "My phone number is 98765-43210 and my pin is 380015."

# 1. Literal pattern: matches the exact characters
print(re.search(r"phone", text))        # <re.Match object; span=(3, 8), match='phone'>
print(re.search(r"email", text))        # None

# 2. A pattern with a special sequence: \d = any digit, + = one or more
m = re.search(r"\d+", text)
print(m.group())                        # 98765   (first run of digits)

# 3. The Match object
m = re.search(r"\d{5}-\d{5}", text)     # exactly 5 digits, hyphen, 5 digits
print(m.group())                        # 98765-43210
print(m.start(), m.end())               # 19 30
print(m.span())                         # (19, 30)
print(text[m.start():m.end()])          # 98765-43210

# 4. Always check for None before using the match
m = re.search(r"\d{10}", text)
if m:
    print("Found:", m.group())
else:
    print("No 10-digit number")         # No 10-digit number

# 5. Raw string vs normal string
print(len("\n"), len(r"\n"))            # 1 2   (raw keeps the backslash)
print(re.findall(r"\bis\b", text))      # ['is', 'is']  (\b = word boundary)
print(re.findall("\bis\b", text))       # []  ("\b" became a backspace character!)

# 6. findall: get ALL matches as a list
print(re.findall(r"\d+", text))         # ['98765', '43210', '380015']
