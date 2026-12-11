"""
Topic: break, continue, pass
----------------------------
- break    : stop the loop completely and jump out of it.
- continue : skip the rest of the current iteration and move to the next one.
- pass     : do nothing; a placeholder where code is required syntactically.

In nested loops, break/continue affect only the INNERMOST loop.
"""

# 1. break: stop at the first number divisible by 7
for n in range(1, 20):
    if n % 7 == 0:
        print("First multiple of 7:", n)    # First multiple of 7: 7
        break

# 2. continue: print only odd numbers
for n in range(1, 10):
    if n % 2 == 0:
        continue                        # skip even numbers
    print(n, end=" ")                   # 1 3 5 7 9
print()

# 3. continue in a while loop (update the counter BEFORE continue)
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(i, end=" ")                   # 1 2 4 5
print()

# 4. pass: empty blocks that will be filled in later
def future_feature():
    pass                                # without pass -> IndentationError


class EmptyModel:
    pass


for n in range(3):
    if n == 1:
        pass                            # nothing happens, the loop continues
    print(n, end=" ")                   # 0 1 2
print()

# 5. break in nested loops: only the inner loop stops
for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break
        print(f"({i},{j})", end=" ")    # (1,1) (2,1) (3,1)
print()

# 6. Practical: skip bad data, stop at a sentinel value
readings = [12, -1, 15, 0, 18, 999, 20]
for r in readings:
    if r == 999:                        # sentinel: end of data
        break
    if r <= 0:                          # invalid reading
        continue
    print("Valid:", r)
# Valid: 12
# Valid: 15
# Valid: 18
