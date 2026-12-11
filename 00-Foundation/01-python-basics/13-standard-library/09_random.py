"""
Topic: random module
--------------------
Generates PSEUDO-random numbers. random.seed(n) makes the sequence repeatable,
which is essential in ML experiments (same split, same results every run).

| Function                     | Returns                                  |
|------------------------------|------------------------------------------|
| random()                     | float in [0.0, 1.0)                      |
| uniform(a, b)                | float between a and b                    |
| randint(a, b)                | int in [a, b] (both inclusive)           |
| randrange(start, stop, step) | int from range(start, stop, step)        |
| choice(seq)                  | one random item                          |
| choices(seq, weights, k)     | k items WITH replacement                 |
| sample(seq, k)               | k unique items WITHOUT replacement       |
| shuffle(list)                | shuffles the list IN PLACE               |
| gauss(mu, sigma)             | normally distributed float               |

Never use random for passwords/tokens: use the `secrets` module.
"""

import random
import secrets

random.seed(42)         # fixed seed -> the outputs below are the same every run

# 1. Random floats
print(random.random())                  # 0.6394267984578837
print(random.uniform(1, 10))            # 1.2250967970040025

# 2. Random integers
print(random.randint(1, 6))             # 3   (dice roll)
print(random.randrange(0, 100, 10))     # 30  (multiple of 10)

# 3. Picking items
fruits = ["apple", "mango", "kiwi", "banana"]
print(random.choice(fruits))            # mango
print(random.choices(fruits, k=3))      # ['apple', 'apple', 'kiwi']   (can repeat)
print(random.choices(["win", "lose"], weights=[1, 9], k=5))   # ['lose', 'lose', 'win', 'win', 'lose']
print(random.sample(fruits, 2))         # ['apple', 'kiwi']   (no repeats)

# 4. Shuffle in place
cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print(cards)                            # [3, 5, 1, 4, 2]

# 5. Gaussian (normal) distribution
print(round(random.gauss(0, 1), 4))     # -1.5419

# 6. Same seed = same sequence
random.seed(7)
a = [random.randint(1, 100) for _ in range(3)]
random.seed(7)
b = [random.randint(1, 100) for _ in range(3)]
print(a == b, a)                        # True [42, 20, 51]

# 7. Practical: train/test split
random.seed(0)
data = list(range(10))
random.shuffle(data)
split = int(0.8 * len(data))
train, test = data[:split], data[split:]
print("train:", train, "test:", test)   # train: [7, 8, 1, 5, 3, 4, 2, 0] test: [9, 6]

# 8. Secure random values (output differs every run)
print(secrets.token_hex(8))             # e.g. 3f9a1c0b7d2e4f61
print(secrets.choice("ABCDEFGH"))       # e.g. D
