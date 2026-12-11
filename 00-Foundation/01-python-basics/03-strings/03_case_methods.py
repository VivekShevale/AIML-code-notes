"""
Topic: Case Methods
-------------------
| Method        | What it does                                    |
|---------------|-------------------------------------------------|
| upper()       | ALL CAPS                                        |
| lower()       | all small                                       |
| title()       | First Letter Of Every Word                      |
| capitalize()  | First letter of the string only, rest lower     |
| swapcase()    | upper <-> lower                                 |
| casefold()    | aggressive lower(), for case-insensitive compare|
All return a NEW string (strings are immutable).
"""

s = "pyTHon is FUN"

# 1. upper() / lower()
print(s.upper())        # PYTHON IS FUN
print(s.lower())        # python is fun

# 2. title()
print(s.title())        # Python Is Fun

# 3. capitalize()
print(s.capitalize())   # Python is fun

# 4. swapcase()
print(s.swapcase())     # PYthON IS fun

# 5. casefold(): like lower() but also handles special letters
german = "Straße"
print(german.lower())               # straße
print(german.casefold())            # strasse
print("STRASSE".casefold() == german.casefold())    # True

# 6. Practical: case-insensitive comparison
user_input = "YES"
print(user_input.lower() == "yes")  # True

# 7. Original string is unchanged
print(s)                # pyTHon is FUN
