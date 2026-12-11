r"""
Topic: Character Classes and Sets
---------------------------------
Shorthand classes:
    \d digit          \D non-digit
    \w word char      \W non-word char      (word char = letter, digit, underscore)
    \s whitespace     \S non-whitespace
    \b word boundary  \B not a word boundary

Custom sets with [ ]:
    [abc]       a or b or c
    [a-z]       range: any lowercase letter
    [A-Za-z0-9] combine ranges
    [^abc]      NEGATION: anything except a, b, c   (^ only negates when it's FIRST inside [])
    Inside [], most metacharacters lose their meaning: [.+*] matches a literal . + or *
"""

import re

text = "User_42 paid Rs.1500 on 04/12/2026 at 10:30 AM!"

# 1. \d and \D
print(re.findall(r"\d+", text))         # ['42', '1500', '04', '12', '2026', '10', '30']
print(re.sub(r"\D", "", "+91 98765-43210"))   # 919876543210  (keep only digits)

# 2. \w and \W
print(re.findall(r"\w+", "hi, there! user_1"))   # ['hi', 'there', 'user_1']
print(re.findall(r"\W", "a-b c!"))               # ['-', ' ', '!']

# 3. \s and \S
print(re.split(r"\s+", "split   on\tany\nspace"))  # ['split', 'on', 'any', 'space']
print(re.findall(r"\S+", "  two  words "))         # ['two', 'words']

# 4. \b word boundary: match whole words only
s = "cat category concat cat."
print(re.findall(r"cat", s))            # ['cat', 'cat', 'cat', 'cat']
print(re.findall(r"\bcat\b", s))        # ['cat', 'cat']  (only the standalone word)
print(re.findall(r"\Bcat", s))          # ['cat']  (cat NOT at a word start: con-cat)

# 5. Custom sets and ranges
print(re.findall(r"[aeiou]", "machine learning"))        # ['a', 'i', 'e', 'e', 'a', 'i']
print(re.findall(r"[A-Z]", "Hello World AI"))            # ['H', 'W', 'A', 'I']
print(re.findall(r"#[0-9a-fA-F]{6}", "color #FF5733 or #1a2b3c"))   # ['#FF5733', '#1a2b3c']

# 6. Negated sets
print(re.findall(r"[^aeiou\s]", "ai ml"))       # ['m', 'l']  (not vowel, not space)
print(re.sub(r"[^a-zA-Z ]", "", "Hi!! I'm #1 :)").strip())   # Hi Im

# 7. Metacharacters are literal inside a set
print(re.findall(r"[.+*?]", "a.b+c*d?"))        # ['.', '+', '*', '?']

# 8. Practical: time and date
print(re.findall(r"\d{2}:\d{2}", text))         # ['10:30']
print(re.findall(r"\d{2}/\d{2}/\d{4}", text))   # ['04/12/2026']
