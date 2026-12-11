"""
Topic: Formatting and Translation Methods
-----------------------------------------
| Method                       | What it does                                         |
|------------------------------|------------------------------------------------------|
| format(*args, **kwargs)      | fill {} placeholders                                 |
| format_map(mapping)          | fill {} placeholders from a dict                     |
| replace(old, new, count)     | replace substring (all, or first `count`)            |
| str.maketrans(x, y, z)       | build a char-mapping table for translate()           |
| translate(table)             | replace/delete characters using that table           |
| encode(encoding, errors)     | str -> bytes (default 'utf-8'); bytes.decode() back  |
"""

# 1. format(): positional, indexed, named
print("Hi {}, you are {}".format("Rajesh", 21))          # Hi Rajesh, you are 21
print("{1} before {0}".format("A", "B"))                # B before A
print("{name} scored {marks}".format(name="Amit", marks=90))   # Amit scored 90

# Format specs inside {}: {:spec}
print("{:.2f}".format(3.14159))         # 3.14
print("{:>8}|".format("right"))         #    right|
print("{:<8}|".format("left"))          # left    |
print("{:^8}|".format("mid"))           #   mid   |
print("{:,}".format(1234567))           # 1,234,567
print("{:05d}".format(42))              # 00042
print("{:.1%}".format(0.856))           # 85.6%

# 2. format_map(): values come from a dict
student = {"name": "Riya", "city": "Pune"}
print("{name} lives in {city}".format_map(student))     # Riya lives in Pune

# 3. replace()
s = "I like Java. Java is good."
print(s.replace("Java", "Python"))      # I like Python. Python is good.
print(s.replace("Java", "Python", 1))   # I like Python. Java is good.
print("a b c".replace(" ", ""))         # abc

# 4. maketrans() + translate()
# (a) map characters one-to-one: x and y must be the same length
table = str.maketrans("aeiou", "12345")
print("education".translate(table))     # 2d5c1t34n

# (b) third argument = characters to DELETE
table = str.maketrans("", "", "!.,?")
print("Hello, World!?".translate(table))    # Hello World

# (c) dict form
table = str.maketrans({"a": "@", "s": "$"})
print("password".translate(table))      # p@$$word

# 5. encode() / decode()
text = "Café"
b = text.encode("utf-8")
print(b, type(b))                       # b'Caf\xc3\xa9' <class 'bytes'>
print(b.decode("utf-8"))                # Café
print(text.encode("ascii", errors="ignore"))    # b'Caf'
print(text.encode("ascii", errors="replace"))   # b'Caf?'
