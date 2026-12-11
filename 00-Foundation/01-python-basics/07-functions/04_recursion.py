"""
Topic: Recursion
----------------
A recursive function CALLS ITSELF to solve a smaller version of the same problem.

Every recursive function needs:
1. Base case      : the condition that stops the recursion
2. Recursive case : calls itself with a smaller input, moving toward the base case

    factorial(4) = 4 * factorial(3)
                 = 4 * 3 * factorial(2)
                 = 4 * 3 * 2 * factorial(1)
                 = 4 * 3 * 2 * 1 = 24

Without a base case -> RecursionError (default limit is about 1000 calls).
"""

import sys


# 1. Factorial
def factorial(n):
    if n <= 1:                          # base case
        return 1
    return n * factorial(n - 1)         # recursive case


print("5! =", factorial(5))             # 5! = 120


# 2. Fibonacci: fib(n) = fib(n-1) + fib(n-2)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print([fib(i) for i in range(10)])      # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


# 3. Sum of digits
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)


print(sum_digits(4567))                 # 22


# 4. Power: base ** exp
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)


print(power(2, 10))                     # 1024


# 5. Reverse a string
def reverse(s):
    if len(s) <= 1:
        return s
    return reverse(s[1:]) + s[0]


print(reverse("python"))                # nohtyp


# 6. Sum of a nested list (recursion shines on nested data)
def deep_sum(items):
    total = 0
    for x in items:
        if isinstance(x, list):
            total += deep_sum(x)        # recurse into the inner list
        else:
            total += x
    return total


print(deep_sum([1, [2, 3], [4, [5, 6]]]))   # 21


# 7. Countdown (shows the call order)
def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n, end=" ")
    countdown(n - 1)


countdown(3)                            # 3 2 1 Go!

# 8. Recursion limit
print("Recursion limit:", sys.getrecursionlimit())  # Recursion limit: 1000

# Recursion vs loop: recursion is shorter for trees/nested data,
# but loops are faster and use less memory for simple counting.
