"""
Practice: Pattern Programs
--------------------------
Rule of thumb for patterns:
- OUTER loop = rows
- INNER loop(s) = what to print in each row (spaces, then stars/numbers)
- print() after the inner loop moves to the next row

Python shortcut: "*" * n repeats a string n times.
"""

n = 5

# 1. Square
print("1. Square")
for i in range(n):
    print("* " * n)

# 2. Right triangle
print("2. Right triangle")
for i in range(1, n + 1):
    print("* " * i)
# *
# * *
# * * *

# 3. Inverted right triangle
print("3. Inverted triangle")
for i in range(n, 0, -1):
    print("* " * i)

# 4. Number triangle (1, 12, 123 ...)
print("4. Number triangle")
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
# 1
# 1 2
# 1 2 3

# 5. Same-number triangle (1, 22, 333 ...)
print("5. Repeated numbers")
for i in range(1, n + 1):
    print((str(i) + " ") * i)

# 6. Floyd's triangle (continuous numbers)
print("6. Floyd's triangle")
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()
# 1
# 2 3
# 4 5 6

# 7. Alphabet triangle
print("7. Alphabet triangle")
for i in range(1, n + 1):
    for j in range(i):
        print(chr(65 + j), end=" ")     # 65 = 'A'
    print()
# A
# A B
# A B C

# 8. Pyramid (spaces + stars)
print("8. Pyramid")
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
#     *
#    ***
#   *****

# 9. Inverted pyramid
print("9. Inverted pyramid")
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))

# 10. Diamond = pyramid + inverted pyramid (without repeating the middle row)
print("10. Diamond")
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))

# 11. Number pyramid (1, 121, 12321 ...)
print("11. Number pyramid")
for i in range(1, n + 1):
    left = "".join(str(j) for j in range(1, i + 1))
    right = left[:-1][::-1]
    print(" " * (n - i) + left + right)
#     1
#    121
#   12321

# 12. Hollow square
print("12. Hollow square")
for i in range(n):
    if i == 0 or i == n - 1:
        print("* " * n)
    else:
        print("* " + "  " * (n - 2) + "*")
