r"""
Topic: Metacharacters
---------------------
Metacharacters are characters with special meaning in a pattern:

    .   ^   $   *   +   ?   {   }   [   ]   \   |   (   )

To match one of them literally, escape it with a backslash: \.  \$  \(  \?
"""

import re

# 1.  .  any single character except newline
print(re.findall(r"c.t", "cat cot cut ct c\nt"))       # ['cat', 'cot', 'cut']

# 2.  ^  start of string
print(re.findall(r"^Hello", "Hello world, Hello"))     # ['Hello'] (only the first)

# 3.  $  end of string
print(re.findall(r"\d+$", "room 12 floor 3"))           # ['3']

# 4.  *  zero or more of the previous item
print(re.findall(r"ab*", "a ab abb abbb"))              # ['a', 'ab', 'abb', 'abbb']

# 5.  +  one or more
print(re.findall(r"ab+", "a ab abb abbb"))              # ['ab', 'abb', 'abbb']

# 6.  ?  zero or one (makes the item optional)
print(re.findall(r"colou?r", "color colour colouur"))   # ['color', 'colour']

# 7.  {n}  {n,}  {n,m}  exact / at least / range of repetitions
print(re.findall(r"\d{3}", "1 12 123 1234"))            # ['123', '123']
print(re.findall(r"\b\d{2,3}\b", "1 12 123 1234"))      # ['12', '123']
print(re.findall(r"\b\d{3,}\b", "1 12 123 1234"))       # ['123', '1234']

# 8.  []  character set: any ONE character inside
print(re.findall(r"[aeiou]", "regex"))                  # ['e', 'e']
print(re.findall(r"gr[ae]y", "gray grey groy"))         # ['gray', 'grey']

# 9.  \  escape a metacharacter or start a special sequence
print(re.findall(r"\$\d+", "cost $50 or 60"))           # ['$50']
print(re.findall(r"\d+\.\d+", "pi 3.14 e 2x7"))         # ['3.14']

# 10.  |  OR (alternation)
print(re.findall(r"cat|dog", "cat, dog, cow"))          # ['cat', 'dog']

# 11.  ()  group: apply a quantifier to many chars / capture a part
print(re.fullmatch(r"(ha)+", "hahaha") is not None)     # True
print(re.findall(r"(?:ha)+", "ha hahaha"))              # ['ha', 'hahaha']
print(re.search(r"gr(a|e)y", "grey").group(1))          # e

# 12. Combining them
pattern = r"^[A-Z][a-z]+ \d{1,3}$"      # Capital word, space, 1-3 digits, nothing else
for s in ["Room 101", "room 101", "Room 1010"]:
    print(s, "->", bool(re.fullmatch(pattern, s)))
# Room 101 -> True
# room 101 -> False
# Room 1010 -> False
