"""
Practice: Logical Programs
--------------------------
Classic programs using if/else and loops. Each one uses a fixed value
so the file runs without input(). Change the values to test other cases.
"""

# 1. Even or odd
n = 17
print(n, "is", "Even" if n % 2 == 0 else "Odd")         # 17 is Odd

# 2. Largest of three numbers
a, b, c = 12, 45, 29
if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c
print("Largest:", largest)                              # Largest: 45

# 3. Leap year: divisible by 4 and not by 100, OR divisible by 400
year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(year, "leap year?", is_leap)                      # 2024 leap year? True

# 4. Prime number check (test divisors up to the square root)
num = 29
is_prime = num > 1
for i in range(2, int(num ** 0.5) + 1):
    if num % i == 0:
        is_prime = False
        break
print(num, "is prime?", is_prime)                       # 29 is prime? True

# 5. Primes in a range
primes = []
for x in range(2, 30):
    for d in range(2, int(x ** 0.5) + 1):
        if x % d == 0:
            break
    else:                                               # no divisor found
        primes.append(x)
print("Primes < 30:", primes)       # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

# 6. Factorial: n! = 1 * 2 * ... * n
n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print(f"{n}! =", fact)                                  # 5! = 120

# 7. Fibonacci series: each term = sum of the previous two
terms = 10
x, y = 0, 1
for _ in range(terms):
    print(x, end=" ")               # 0 1 1 2 3 5 8 13 21 34
    x, y = y, x + y
print()

# 8. Sum of digits
num = 4567
total = 0
while num > 0:
    total += num % 10               # take the last digit
    num //= 10                      # remove the last digit
print("Sum of digits:", total)                          # Sum of digits: 22

# 9. Reverse a number
num = 1234
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print("Reversed:", rev)                                 # Reversed: 4321

# 10. Palindrome number and string
num = 12321
print(num, "palindrome?", str(num) == str(num)[::-1])   # 12321 palindrome? True
word = "Madam"
print(word, "palindrome?", word.lower() == word.lower()[::-1])   # Madam palindrome? True

# 11. Armstrong number: sum of each digit ** number_of_digits equals the number
num = 153
power = len(str(num))
arm_sum = sum(int(d) ** power for d in str(num))
print(num, "Armstrong?", arm_sum == num)                # 153 Armstrong? True (1+125+27)

# 12. GCD (Euclid's algorithm) and LCM
p, q = 48, 18
x, y = p, q
while y:
    x, y = y, x % y
gcd = x
print("GCD:", gcd, "LCM:", p * q // gcd)                # GCD: 6 LCM: 144

# 13. Count vowels and consonants
text = "Python Programming"
vowels = consonants = 0
for ch in text.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1
print("Vowels:", vowels, "Consonants:", consonants)     # Vowels: 4 Consonants: 13

# 14. Multiplication table
n = 7
for i in range(1, 11):
    print(f"{n} x {i:2} = {n * i}")
