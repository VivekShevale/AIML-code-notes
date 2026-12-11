"""
Topic: List Comprehensions
--------------------------
A short, readable way to build a new list from an iterable.

Syntax:
    [expression for item in iterable]
    [expression for item in iterable if condition]          -> filter
    [expr_if_true if condition else expr_if_false for item in iterable]   -> transform

Equivalent loop:
    result = []
    for item in iterable:
        if condition:
            result.append(expression)
"""

# 1. Basic: squares
squares_loop = []
for x in range(1, 6):
    squares_loop.append(x * x)

squares = [x * x for x in range(1, 6)]
print(squares_loop)     # [1, 4, 9, 16, 25]
print(squares)          # [1, 4, 9, 16, 25]  (same result, one line)

# 2. With a filter (if at the END)
evens = [x for x in range(1, 11) if x % 2 == 0]
print(evens)            # [2, 4, 6, 8, 10]

# 3. With if-else (if-else at the START)
labels = ["even" if x % 2 == 0 else "odd" for x in range(1, 6)]
print(labels)           # ['odd', 'even', 'odd', 'even', 'odd']

# 4. On strings
words = ["python", "java", "go"]
print([w.upper() for w in words])           # ['PYTHON', 'JAVA', 'GO']
print([len(w) for w in words])              # [6, 4, 2]
print([ch for ch in "hello" if ch not in "aeiou"])   # ['h', 'l', 'l']

# 5. Clean user data
raw = ["  amit ", "RIYA", " karan"]
print([name.strip().title() for name in raw])   # ['Amit', 'Riya', 'Karan']

# 6. Nested loops in a comprehension
pairs = [(x, y) for x in [1, 2] for y in ["a", "b"]]
print(pairs)            # [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]

# 7. Flatten a nested list
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [val for row in matrix for val in row]
print(flat)             # [1, 2, 3, 4, 5, 6]

# 8. Create a 2-D list (matrix)
grid = [[0 for _ in range(3)] for _ in range(2)]
print(grid)             # [[0, 0, 0], [0, 0, 0]]

# 9. Multiplication table
table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(table)            # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# Tip: if a comprehension needs more than one line to read, use a normal loop.
