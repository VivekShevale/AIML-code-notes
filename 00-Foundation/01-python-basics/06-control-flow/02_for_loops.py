"""
Topic: for Loops
----------------
A for loop iterates over each item of any iterable (list, string, tuple, dict, range...).

    for item in iterable:
        ...
    else:
        ...   # optional: runs only if the loop was NOT stopped by break

range(start, stop, step) generates numbers from start up to (not including) stop.
"""

# 1. Looping over a list
fruits = ["apple", "mango", "kiwi"]
for fruit in fruits:
    print(fruit)
# apple
# mango
# kiwi

# 2. Looping over a string (character by character)
for ch in "Hi!":
    print(ch, end=" ")                  # H i !
print()

# 3. range()
for i in range(5):
    print(i, end=" ")                   # 0 1 2 3 4
print()
for i in range(2, 11, 2):
    print(i, end=" ")                   # 2 4 6 8 10
print()
for i in range(5, 0, -1):
    print(i, end=" ")                   # 5 4 3 2 1
print()

# 4. Looping with an index using range(len(...))
for i in range(len(fruits)):
    print(i, fruits[i])
# 0 apple
# 1 mango
# 2 kiwi

# 5. Looping over a dictionary
prices = {"pen": 10, "book": 50}
for item, price in prices.items():
    print(f"{item}: Rs.{price}")
# pen: Rs.10
# book: Rs.50

# 6. Accumulating a result
total = 0
for n in range(1, 11):
    total += n
print("Sum 1-10 =", total)              # Sum 1-10 = 55

# 7. Nested loops: multiplication table 1-3
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end="\t")
    print()
# 1   2   3
# 2   4   6
# 3   6   9

# 8. for-else: else runs if the loop completed without break
nums = [3, 5, 7]
for n in nums:
    if n % 2 == 0:
        print("Found an even number")
        break
else:
    print("No even number found")       # No even number found
