"""
Topic: while Loops
------------------
A while loop repeats as long as its condition stays True.
Use it when the number of iterations is NOT known in advance.

    while condition:
        ...
    else:
        ...   # optional: runs when the condition becomes False (not on break)

Always change something inside the loop, or it will run forever (infinite loop).
"""

# 1. Basic while loop
count = 1
while count <= 5:
    print(count, end=" ")               # 1 2 3 4 5
    count += 1
print()

# 2. Countdown
n = 3
while n > 0:
    print("T-minus", n)
    n -= 1
print("Liftoff!")
# T-minus 3
# T-minus 2
# T-minus 1
# Liftoff!

# 3. Unknown number of iterations: count the digits of a number
num = 987654
digits = 0
while num > 0:
    num //= 10
    digits += 1
print("Digits:", digits)                # Digits: 6

# 4. Infinite loop with break (common for menus, retries, servers)
attempts = ["1111", "2222", "1234"]     # simulated user inputs
i = 0
while True:
    pin = attempts[i]
    i += 1
    if pin == "1234":
        print("Unlocked after", i, "attempts")   # Unlocked after 3 attempts
        break

# 5. while-else: else runs when the condition becomes False
x = 0
while x < 3:
    x += 1
else:
    print("Loop finished normally, x =", x)      # Loop finished normally, x = 3

# 6. while-else with break: else is skipped
balance = 100
while balance > 0:
    balance -= 40
    if balance < 50:
        print("Low balance, stopping at", balance)   # Low balance, stopping at 20
        break
else:
    print("This will NOT print")
