"""
Topic: String Basics
--------------------
A string (str) is an ordered, IMMUTABLE sequence of characters.

Ways to write a string:
- 'single quotes'
- "double quotes"     (same as single; handy when the text contains ')
- '''triple quotes''' or three double quotes  -> multiline strings

Operations:
- Concatenation : "a" + "b"   -> "ab"
- Repetition    : "ab" * 3    -> "ababab"
- Membership    : "a" in "cat" -> True
"""

# 1. Representation
s1 = 'Hello'
s2 = "World"
s3 = "It's Python"              # ' inside double quotes
s4 = 'He said "Hi"'             # " inside single quotes
print(s1, s2, s3, s4)           # Hello World It's Python He said "Hi"

# 2. Multiline string
address = '''Line 1: Ahmedabad
Line 2: Gujarat
Line 3: India'''
print(address)
# Line 1: Ahmedabad
# Line 2: Gujarat
# Line 3: India

# 3. Concatenation (+): only str with str
full = s1 + " " + s2
print(full)                     # Hello World
print("Age: " + str(21))        # Age: 21

# 4. Repetition (*)
print("-" * 20)                 # --------------------
print("Ha" * 3)                 # HaHaHa

# 5. Membership (in / not in)
print("World" in full)          # True
print("java" not in full)       # True

# 6. Length and comparison
print(len(full))                # 11
print("apple" < "banana")       # True (compared letter by letter, by Unicode value)
print("a" == "A")               # False (case-sensitive)

# 7. Looping over characters
for ch in "Hey":
    print(ch, end=" ")          # H e y
print()

# 8. Immutability: cannot change a character in place
name = "python"
# name[0] = "P"                 # TypeError: 'str' object does not support item assignment
name = "P" + name[1:]           # create a NEW string instead
print(name)                     # Python

# 9. Character <-> Unicode code
print(ord("A"), chr(97))        # 65 a
