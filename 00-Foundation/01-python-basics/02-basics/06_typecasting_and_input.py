"""
Topic: Typecasting and input()
------------------------------
Typecasting = converting a value from one type to another.

1. Implicit: Python converts automatically (int + float -> float), no data loss.
2. Explicit: you convert using functions: int(), float(), str(), bool(), list()...

input(prompt) ALWAYS returns a str, so convert it before doing math.
"""

# 1. Implicit typecasting
x = 10          # int
y = 2.5         # float
z = x + y
print(z, type(z))               # 12.5 <class 'float'>
print(True + 5)                 # 6 (bool -> int)

# 2. Explicit: int()
print(int(9.99))                # 9       (truncates, does NOT round)
print(int("42"))                # 42
print(int("1010", 2))           # 10      (binary string -> int)
# int("3.5")                    # ValueError: invalid literal for int()
print(int(float("3.5")))        # 3       (str -> float -> int)

# 3. Explicit: float()
print(float(7))                 # 7.0
print(float("3.14"))            # 3.14

# 4. Explicit: str()
print(str(100) + "%")           # 100%
print(str(3.5), str(True))      # 3.5 True

# 5. bool(): 0, 0.0, "", [], {}, None are False; everything else is True
print(bool(0), bool(""), bool([]))      # False False False
print(bool(5), bool("hi"), bool([0]))   # True True True

# 6. Converting between collections
print(list("abc"))              # ['a', 'b', 'c']
print(tuple([1, 2]))            # (1, 2)
print(set([1, 1, 2]))           # {1, 2}

# 7. input(): reads a line from the keyboard as a string
name = input("Enter your name: ")
age = int(input("Enter your age: "))            # convert str -> int
height = float(input("Enter height (m): "))     # convert str -> float
print(f"Hi {name}, next year you'll be {age + 1}. Height: {height} m")

# 8. Reading several values on one line
a, b = map(int, input("Enter two numbers separated by space: ").split())
print("Sum =", a + b)
# Enter two numbers separated by space: 4 6
# Sum = 10
