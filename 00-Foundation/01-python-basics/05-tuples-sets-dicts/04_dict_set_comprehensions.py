"""
Topic: Dictionary and Set Comprehensions
----------------------------------------
A short way to build a dict or set from any iterable in one line.

Dict:  {key_expr: value_expr for item in iterable if condition}
Set:   {expr for item in iterable if condition}
"""

# 1. Dict comprehension: number -> square
squares = {n: n ** 2 for n in range(1, 6)}
print(squares)                      # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Same thing with a normal loop
squares_loop = {}
for n in range(1, 6):
    squares_loop[n] = n ** 2

# 2. With a condition
even_sq = {n: n ** 2 for n in range(1, 11) if n % 2 == 0}
print(even_sq)                      # {2: 4, 4: 16, 6: 36, 8: 64, 10: 100}

# 3. From two lists using zip()
names = ["Amit", "Riya", "Karan"]
marks = [78, 92, 65]
result = {name: mark for name, mark in zip(names, marks)}
print(result)                       # {'Amit': 78, 'Riya': 92, 'Karan': 65}

# 4. Filtering an existing dict
passed = {k: v for k, v in result.items() if v >= 70}
print(passed)                       # {'Amit': 78, 'Riya': 92}

# 5. Transforming values with if-else
grade = {k: ("Pass" if v >= 70 else "Fail") for k, v in result.items()}
print(grade)                        # {'Amit': 'Pass', 'Riya': 'Pass', 'Karan': 'Fail'}

# 6. Swapping keys and values
inverted = {v: k for k, v in result.items()}
print(inverted)                     # {78: 'Amit', 92: 'Riya', 65: 'Karan'}

# 7. Word lengths
words = ["python", "ai", "ml"]
print({w: len(w) for w in words})   # {'python': 6, 'ai': 2, 'ml': 2}

# 8. Set comprehension: unique values
nums = [1, 2, 2, 3, 4, 4, 5]
unique_sq = {n * n for n in nums}
print(unique_sq)                    # {1, 4, 9, 16, 25}

# 9. Set comprehension with a condition
text = "Hello World"
vowels = {ch.lower() for ch in text if ch.lower() in "aeiou"}
print(vowels)                       # {'e', 'o'}
