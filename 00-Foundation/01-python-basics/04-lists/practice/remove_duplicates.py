"""
Practice: Remove Duplicates from a List
---------------------------------------
Problem: Given a list with repeated values, create a new list with each value only once.

Input : [3, 1, 3, 2, 1, 5, 2]
Output: [3, 1, 2, 5]
"""

nums = [3, 1, 3, 2, 1, 5, 2]

# Method 1: loop + membership check (keeps order)
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print("Loop      :", unique)            # Loop      : [3, 1, 2, 5]

# Method 2: set() (fastest, but order is NOT guaranteed)
print("set()     :", list(set(nums)))   # set()     : [1, 2, 3, 5]

# Method 3: dict.fromkeys() (fast AND keeps order; dict keys are unique)
print("fromkeys  :", list(dict.fromkeys(nums)))   # fromkeys  : [3, 1, 2, 5]

# Bonus: which values were duplicated?
duplicates = sorted({n for n in nums if nums.count(n) > 1})
print("Duplicated:", duplicates)        # Duplicated: [1, 2, 3]
