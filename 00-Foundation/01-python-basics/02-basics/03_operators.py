"""
Topic: Operators
----------------
Operators perform operations on values (operands).

| Group       | Operators                              |
|-------------|----------------------------------------|
| Arithmetic  | +  -  *  /  //  %  **                  |
| Assignment  | =  +=  -=  *=  /=  //=  %=  **=  etc.  |
| Comparison  | ==  !=  >  <  >=  <=                   |
| Logical     | and  or  not                           |
| Identity    | is  is not                             |
| Membership  | in  not in                             |
| Bitwise     | &  |  ^  ~  <<  >>                     |
"""

a, b = 10, 3

# 1. Arithmetic
print("--- Arithmetic ---")
print(a + b)        # 13
print(a - b)        # 7
print(a * b)        # 30
print(a / b)        # 3.3333333333333335  (true division, always float)
print(a // b)       # 3                   (floor division)
print(a % b)        # 1                   (remainder)
print(a ** b)       # 1000                (power)
print(-7 // 2)      # -4                  (floors toward negative infinity)

# 2. Assignment
print("--- Assignment ---")
x = 5
x += 3              # x = x + 3
print(x)            # 8
x *= 2              # x = x * 2
print(x)            # 16
x //= 5             # x = x // 5
print(x)            # 3
x **= 2             # x = x ** 2
print(x)            # 9
# Note: Python has no x++ or x--

# 3. Comparison: result is always bool
print("--- Comparison ---")
print(a == b, a != b)       # False True
print(a > b, a < b)         # True False
print(a >= 10, b <= 2)      # True False
print(1 < 5 < 10)           # True (chained comparison)

# 4. Logical
print("--- Logical ---")
print(a > 5 and b > 5)      # False  (both must be True)
print(a > 5 or b > 5)       # True   (at least one True)
print(not a > 5)            # False  (reverses)
# Short-circuit: 'and'/'or' return an operand, not always True/False
print(0 or "default")       # default
print(5 and 0)              # 0

# 5. Identity: are they the SAME object in memory?
print("--- Identity ---")
l1 = [1, 2]
l2 = [1, 2]
l3 = l1
print(l1 == l2)             # True   (same value)
print(l1 is l2)             # False  (different objects)
print(l1 is l3)             # True   (same object)
print(None is None)         # True   (always compare None with 'is')

# 6. Membership: is the value present in a sequence?
print("--- Membership ---")
fruits = ["apple", "mango"]
print("apple" in fruits)        # True
print("kiwi" not in fruits)     # True
print("th" in "Python")         # True
print("age" in {"age": 21})     # True (checks dict KEYS)

# 7. Bitwise: work on binary digits.  10 = 1010, 3 = 0011
print("--- Bitwise ---")
print(a & b)        # 2    AND    1010 & 0011 = 0010
print(a | b)        # 11   OR     1010 | 0011 = 1011
print(a ^ b)        # 9    XOR    1010 ^ 0011 = 1001
print(~a)           # -11  NOT    ~x = -(x+1)
print(a << 1)       # 20   left shift  = multiply by 2
print(a >> 1)       # 5    right shift = floor-divide by 2
print(bin(a))       # 0b1010

# 8. Precedence: ** > * / // % > + - > comparison > not > and > or
print("--- Precedence ---")
print(2 + 3 * 4)        # 14
print((2 + 3) * 4)      # 20
print(2 ** 3 ** 2)      # 512 (** is right-to-left: 3**2 first)
