"""
Topic: f-strings (Formatted String Literals)
--------------------------------------------
Syntax:  f"text {expression:format_spec}"

- Prefix the string with f or F.
- Any Python expression can go inside { }.
- Faster and more readable than format() or % formatting. Use this by default.
"""

name = "Rajesh"
age = 21
price = 1234.5678

# 1. Variables
print(f"My name is {name} and I am {age}")      # My name is Rajesh and I am 21

# 2. Expressions and method calls
print(f"Next year: {age + 1}")                  # Next year: 22
print(f"Upper: {name.upper()}")                 # Upper: RAJESH
print(f"Even? {'yes' if age % 2 == 0 else 'no'}")   # Even? no

# 3. Number formatting
print(f"{price:.2f}")       # 1234.57    (2 decimal places)
print(f"{price:,.2f}")      # 1,234.57   (thousand separator)
print(f"{42:05d}")          # 00042      (zero padding)
print(f"{0.756:.1%}")       # 75.6%      (percentage)
print(f"{255:b} {255:x} {255:o}")   # 11111111 ff 377 (binary, hex, octal)
print(f"{1500000:.2e}")     # 1.50e+06   (scientific)

# 4. Alignment and width
print(f"[{name:<10}]")      # [Rajesh    ]
print(f"[{name:>10}]")      # [    Rajesh]
print(f"[{name:^10}]")      # [  Rajesh  ]
print(f"[{name:*^11}]")     # [**Rajesh***]

# 5. Debugging with = (prints the expression and its value)
x, y = 5, 3
print(f"{x=}, {y=}, {x * y=}")      # x=5, y=3, x * y=15

# 6. Dicts and quotes: use different quotes inside
student = {"name": "Amit", "marks": 88}
print(f"{student['name']} got {student['marks']}")  # Amit got 88

# 7. Literal braces: double them
print(f"{{name}} = {name}")         # {name} = Rajesh

# 8. Multiline f-string
report = (
    f"Name : {name}\n"
    f"Age  : {age}\n"
    f"Price: {price:.1f}"
)
print(report)
# Name : Rajesh
# Age  : 21
# Price: 1234.6

# 9. Comparison of the three formatting styles
print("%s is %d" % (name, age))         # old % style
print("{} is {}".format(name, age))     # format()
print(f"{name} is {age}")               # f-string (preferred)
