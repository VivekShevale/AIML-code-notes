"""
Topic: math module
------------------
Mathematical functions for real numbers (for arrays, use NumPy).

| Group          | Functions                                              |
|----------------|--------------------------------------------------------|
| Constants      | pi, e, tau, inf, nan                                   |
| Rounding       | ceil, floor, trunc, (built-in round)                   |
| Power / log    | sqrt, isqrt, pow, exp, log, log2, log10                |
| Trigonometry   | sin, cos, tan, radians, degrees, hypot                 |
| Number theory  | factorial, gcd, lcm, comb, perm                        |
| Other          | fabs, fsum, prod, dist, isclose, isnan, isinf          |
"""

import math

# 1. Constants
print(math.pi, math.e)                  # 3.141592653589793 2.718281828459045
print(math.inf > 10**100)               # True
print(math.isnan(math.nan))             # True

# 2. Rounding
print(math.ceil(4.2), math.floor(4.8))  # 5 4
print(math.trunc(-4.8), math.floor(-4.8))   # -4 -5
print(round(2.5), round(3.5))           # 2 4   (built-in round uses banker's rounding)
print(round(3.14159, 2))                # 3.14

# 3. Power, roots, logs
print(math.sqrt(16), math.isqrt(17))    # 4.0 4
print(math.pow(2, 10))                  # 1024.0  (always float; 2 ** 10 gives int)
print(math.exp(1))                      # 2.718281828459045
print(math.log(math.e), math.log(8, 2)) # 1.0 3.0
print(math.log2(1024), math.log10(1000))    # 10.0 3.0

# 4. Trigonometry: works in RADIANS
print(math.sin(math.radians(30)))       # 0.49999999999999994  (float precision!)
print(round(math.cos(math.pi), 2))      # -1.0
print(math.degrees(math.pi / 2))        # 90.0
print(math.hypot(3, 4))                 # 5.0

# 5. Number theory
print(math.factorial(5))                # 120
print(math.gcd(12, 18), math.lcm(4, 6)) # 6 12
print(math.comb(5, 2), math.perm(5, 2)) # 10 20   (nCr, nPr)

# 6. Float-safe helpers
print(0.1 + 0.2 == 0.3)                 # False
print(math.isclose(0.1 + 0.2, 0.3))     # True
print(sum([0.1] * 10), math.fsum([0.1] * 10))   # 0.9999999999999999 1.0
print(math.prod([1, 2, 3, 4]))          # 24
print(math.fabs(-3))                    # 3.0

# 7. Practical: Euclidean distance and sigmoid (used in ML)
print(math.dist([0, 0], [3, 4]))        # 5.0


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


print(round(sigmoid(0), 2), round(sigmoid(4), 4))   # 0.5 0.982
