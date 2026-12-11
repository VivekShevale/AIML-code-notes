"""
Topic: Conditional Statements (if, if-else, elif, nested if)
------------------------------------------------------------
Run a block of code only when a condition is True.

    if condition:
        ...
    elif other_condition:
        ...
    else:
        ...

- Conditions can be any expression; 0, "", [], None are treated as False.
- elif can repeat many times; else is optional and comes last.
"""

marks = 82

# 1. Simple if
if marks >= 40:
    print("Pass")                       # Pass

# 2. if-else
age = 16
if age >= 18:
    print("Can vote")
else:
    print("Cannot vote")                # Cannot vote

# 3. if-elif-else ladder (first True branch wins, the rest are skipped)
if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 40:
    grade = "C"
else:
    grade = "Fail"
print("Grade:", grade)                  # Grade: A

# 4. Nested if: an if inside another if
username, password = "admin", "1234"
if username == "admin":
    if password == "1234":
        print("Login successful")       # Login successful
    else:
        print("Wrong password")
else:
    print("Unknown user")

# 5. Combining conditions with and / or / not
temp, raining = 30, False
if temp > 25 and not raining:
    print("Go outside")                 # Go outside

# 6. Truthy / falsy values
items = []
if not items:
    print("List is empty")              # List is empty

# 7. Conditional (ternary) expression: value_if_true if condition else value_if_false
n = 7
result = "Even" if n % 2 == 0 else "Odd"
print(n, "is", result)                  # 7 is Odd

# 8. match-case (Python 3.10+): cleaner than a long elif chain on one value
day = 3
match day:
    case 1 | 7:
        print("Weekend")
    case 2 | 3 | 4 | 5 | 6:
        print("Weekday")                # Weekday
    case _:
        print("Invalid day")            # _ is the default case
