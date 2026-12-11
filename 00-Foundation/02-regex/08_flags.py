r"""
Topic: Regex Flags
------------------
Flags change how a pattern behaves. Pass them as the `flags` argument,
combine with |, or write them inline at the start of the pattern.

| Flag           | Short | Inline | Effect                                   |
|----------------|-------|--------|------------------------------------------|
| re.IGNORECASE  | re.I  | (?i)   | case-insensitive                         |
| re.MULTILINE   | re.M  | (?m)   | ^ and $ match at start/end of EVERY line |
| re.DOTALL      | re.S  | (?s)   | . also matches newline                   |
| re.VERBOSE     | re.X  | (?x)   | ignore spaces, allow # comments          |
| re.ASCII       | re.A  | (?a)   | \w \d \s match ASCII only                |
"""

import re

# 1. IGNORECASE
print(re.findall(r"python", "Python PYTHON python"))            # ['python']
print(re.findall(r"python", "Python PYTHON python", re.I))      # ['Python', 'PYTHON', 'python']
print(re.findall(r"(?i)python", "Python PYTHON"))               # ['Python', 'PYTHON'] (inline)

# 2. MULTILINE
lines = "id: 1\nid: 2\nid: 3"
print(re.findall(r"^id: (\d)", lines))          # ['1']            (only string start)
print(re.findall(r"^id: (\d)", lines, re.M))    # ['1', '2', '3']  (every line start)

# 3. DOTALL
block = "<p>line one\nline two</p>"
print(re.findall(r"<p>(.*)</p>", block))        # []  (. stops at \n)
print(re.findall(r"<p>(.*)</p>", block, re.S))  # ['line one\nline two']

# 4. VERBOSE: write readable patterns with comments
phone = re.compile(r"""
    (\+91[\s-]?)?     # optional country code
    ([6-9]\d{4})      # first 5 digits, starts with 6-9
    [\s-]?            # optional separator
    (\d{5})           # last 5 digits
""", re.X)
print(phone.fullmatch("+91 98765-43210").groups())   # ('+91 ', '98765', '43210')

# 5. ASCII: \w normally matches Unicode letters too
print(re.findall(r"\w+", "café naïve"))          # ['café', 'naïve']
print(re.findall(r"\w+", "café naïve", re.A))    # ['caf', 'na', 've']

# 6. Combining flags with |
text = "Start\nstart here"
print(re.findall(r"^start", text, re.I | re.M))  # ['Start', 'start']
