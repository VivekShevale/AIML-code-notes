r"""
Topic: Quantifiers, Greedy vs Lazy
----------------------------------
Quantifiers say HOW MANY times the previous item repeats:

| Greedy | Lazy    | Meaning          |
|--------|---------|------------------|
| *      | *?      | 0 or more        |
| +      | +?      | 1 or more        |
| ?      | ??      | 0 or 1           |
| {n,m}  | {n,m}?  | n to m times     |

Greedy (default): match as MUCH as possible, then give back if needed.
Lazy (add ?):     match as LITTLE as possible.
"""

import re

# 1. Basic quantifiers
print(re.findall(r"\d*", "a12"))           # ['', '12', '']  (* can match empty!)
print(re.findall(r"\d+", "a12b345"))       # ['12', '345']
print(re.findall(r"https?", "http https")) # ['http', 'https']
print(re.findall(r"\d{2,4}", "12345678"))  # ['1234', '5678']

# 2. Greedy problem: grab everything between the FIRST < and the LAST >
html = "<b>bold</b> and <i>italic</i>"
print(re.findall(r"<.+>", html))           # ['<b>bold</b> and <i>italic</i>']

# 3. Lazy fix: stop at the nearest >
print(re.findall(r"<.+?>", html))          # ['<b>', '</b>', '<i>', '</i>']

# 4. Extracting quoted text
s = 'He said "hello" and "bye"'
print(re.findall(r'"(.*)"', s))            # ['hello" and "bye']   greedy (wrong)
print(re.findall(r'"(.*?)"', s))           # ['hello', 'bye']      lazy (right)

# 5. Alternative to lazy: a negated set is often clearer and faster
print(re.findall(r'"([^"]*)"', s))         # ['hello', 'bye']

# 6. Lazy {n,m}?
print(re.findall(r"\d{2,4}?", "12345678")) # ['12', '34', '56', '78']
