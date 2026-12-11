"""
Practice: String-Length Counting
--------------------------------
Problem: Given a list of strings, find the length of each string,
then find the longest/shortest string and group words by length.

Input : ["python", "java", "c", "javascript"]
Output: [6, 4, 1, 10]
"""

words = ["python", "java", "c", "javascript"]

# Method 1: loop
lengths = []
for w in words:
    lengths.append(len(w))
print("Loop          :", lengths)       # Loop          : [6, 4, 1, 10]

# Method 2: list comprehension
print("Comprehension :", [len(w) for w in words])   # Comprehension : [6, 4, 1, 10]

# Method 3: map()
print("map()         :", list(map(len, words)))     # map()         : [6, 4, 1, 10]

# Word -> length pairs
for w in words:
    print(f"{w:<12}{len(w)}")
# python      6
# java        4
# c           1
# javascript  10

# Longest and shortest
print("Longest :", max(words, key=len))     # Longest : javascript
print("Shortest:", min(words, key=len))     # Shortest: c

# Words longer than 3 characters
print([w for w in words if len(w) > 3])     # ['python', 'java', 'javascript']

# Count characters in a sentence without counting spaces
sentence = "I love Python"
print(len(sentence.replace(" ", "")))       # 11
