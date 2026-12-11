"""
Topic: Indexing and Slicing
---------------------------
Indexing: s[i] gets ONE character.
     P   y   t   h   o   n
     0   1   2   3   4   5
    -6  -5  -4  -3  -2  -1

Slicing: s[start:end:step] gets a SUBSTRING.
- start : first index included          (default 0)
- end   : stop BEFORE this index        (default len(s))
- step  : jump size, negative = reverse (default 1)
Slicing never raises IndexError; out-of-range values are clipped.
"""

s = "Python"

# 1. Positive indexing
print(s[0])         # P
print(s[3])         # h

# 2. Negative indexing (count from the end)
print(s[-1])        # n   (last character)
print(s[-3])        # h

# s[10]             # IndexError: string index out of range

# 3. Basic slicing [start:end]
print(s[0:4])       # Pyth   (index 0,1,2,3)
print(s[2:])        # thon   (from 2 to end)
print(s[:3])        # Pyt    (start to 2)
print(s[:])         # Python (full copy)

# 4. Negative slicing
print(s[-4:-1])     # tho
print(s[-3:])       # hon    (last 3 characters)

# 5. Step
print(s[::2])       # Pto    (every 2nd character)
print(s[1::2])      # yhn

# 6. Reverse with negative step
print(s[::-1])      # nohtyP
print(s[4:1:-1])    # oht

# 7. Out-of-range slice is safe
print(s[2:100])     # thon

# 8. Practical: palindrome check
word = "madam"
print(word == word[::-1])   # True
