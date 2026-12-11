"""
Topic: Validation Methods (is...)
---------------------------------
All return True/False. Empty string "" returns False for all (except isprintable, isascii).

| Method          | True when...                                             |
|-----------------|----------------------------------------------------------|
| isalpha()       | only letters                                             |
| isalnum()       | only letters and/or digits                               |
| isdigit()       | only digits (includes superscripts like ²)               |
| isdecimal()     | only decimal digits 0-9 (strictest)                      |
| isnumeric()     | digits + numeric chars like ½, Ⅻ (widest)                |
| isupper()       | all cased letters are uppercase                          |
| islower()       | all cased letters are lowercase                          |
| istitle()       | Every Word Starts With Capital                           |
| isspace()       | only whitespace (space, \t, \n)                          |
| isidentifier()  | valid Python variable name                               |
| isprintable()   | no non-printable chars like \n, \t                       |
| isascii()       | all chars are ASCII (code < 128)                         |
"""

# 1. isalpha(), isalnum()
print("Python".isalpha(), "Py3".isalpha())      # True False
print("Py3".isalnum(), "Py 3".isalnum())        # True False (space is not alnum)

# 2. isdigit(), isdecimal(), isnumeric()
for v in ["123", "²", "½", "12.5"]:
    print(v, v.isdecimal(), v.isdigit(), v.isnumeric())
# 123 True True True
# ² False True True
# ½ False False True
# 12.5 False False False   ('.' is not a digit)

# 3. isupper(), islower(), istitle()
print("HELLO".isupper(), "hello".islower())     # True True
print("HELLO 123".isupper())                    # True (digits are ignored)
print("Hello World".istitle(), "Hello world".istitle())   # True False

# 4. isspace()
print("   \t\n".isspace(), " a ".isspace())     # True False

# 5. isidentifier()
print("my_var".isidentifier())      # True
print("2var".isidentifier())        # False
print("class".isidentifier())       # True (syntax-valid; use keyword.iskeyword() to check keywords)

# 6. isprintable()
print("Hello".isprintable(), "Hi\n".isprintable())   # True False

# 7. isascii()
print("abc".isascii(), "café".isascii())        # True False

# 8. Practical: validate a username and a mobile number
username = "rajesh_21"
mobile = "9876543210"
print(username.replace("_", "").isalnum())      # True
print(mobile.isdigit() and len(mobile) == 10)   # True
