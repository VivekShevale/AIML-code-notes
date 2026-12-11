"""
Topic: Creating Lists, Indexing, Slicing and Nested Lists
---------------------------------------------------------
A list is an ORDERED, MUTABLE collection written in [ ].
- Allows duplicates
- Can hold mixed types
- Indexing and slicing work exactly like strings: lst[i], lst[start:end:step]
- Unlike strings, items CAN be changed in place
"""

# 1. Creating lists
empty = []
nums = [10, 20, 30, 40, 50]
mixed = [1, "two", 3.0, True, None]
from_range = list(range(1, 6))
from_string = list("abc")
repeated = [0] * 5
print(empty, nums, mixed)       # [] [10, 20, 30, 40, 50] [1, 'two', 3.0, True, None]
print(from_range, from_string)  # [1, 2, 3, 4, 5] ['a', 'b', 'c']
print(repeated)                 # [0, 0, 0, 0, 0]

# 2. Indexing
print(nums[0], nums[-1])        # 10 50

# 3. Slicing
print(nums[1:4])                # [20, 30, 40]
print(nums[:2])                 # [10, 20]
print(nums[::2])                # [10, 30, 50]
print(nums[::-1])               # [50, 40, 30, 20, 10]

# 4. Modifying (lists are mutable)
nums[0] = 11
print(nums)                     # [11, 20, 30, 40, 50]
nums[1:3] = [21, 31]            # replace a slice
print(nums)                     # [11, 21, 31, 40, 50]
del nums[-1]                    # delete by index
print(nums)                     # [11, 21, 31, 40]

# 5. Operations
print([1, 2] + [3, 4])          # [1, 2, 3, 4]   concatenation
print([1, 2] * 2)               # [1, 2, 1, 2]   repetition
print(21 in nums)               # True           membership

# 6. Looping
for n in nums:
    print(n, end=" ")           # 11 21 31 40
print()

# 7. Nested lists (list inside list) -> used for matrices / tables
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print(matrix[1])                # [4, 5, 6]      (row 1)
print(matrix[1][2])             # 6              (row 1, column 2)
print(matrix[-1][-1])           # 9
matrix[0][0] = 100
print(matrix[0])                # [100, 2, 3]

for row in matrix:
    for val in row:
        print(val, end="\t")
    print()
# 100  2  3
# 4    5  6
# 7    8  9

# 8. Assignment does NOT copy: both names point to the same list
a = [1, 2, 3]
b = a
b.append(4)
print(a)                        # [1, 2, 3, 4]   (a changed too!)
c = a[:]                        # slicing makes a copy
c.append(5)
print(a, c)                     # [1, 2, 3, 4] [1, 2, 3, 4, 5]
