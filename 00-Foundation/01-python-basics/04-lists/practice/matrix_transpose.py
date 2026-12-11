"""
Practice: Matrix Transpose
--------------------------
Problem: Transpose a matrix, i.e. turn rows into columns.
Element at [i][j] moves to [j][i].

Input :  1 2 3          Output:  1 4
         4 5 6                   2 5
                                 3 6
"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
rows, cols = len(matrix), len(matrix[0])

# Method 1: nested loops
result = [[0] * rows for _ in range(cols)]      # cols x rows matrix of zeros
for i in range(rows):
    for j in range(cols):
        result[j][i] = matrix[i][j]
print("Loops        :", result)     # Loops        : [[1, 4], [2, 5], [3, 6]]

# Method 2: list comprehension
result = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
print("Comprehension:", result)     # Comprehension: [[1, 4], [2, 5], [3, 6]]

# Method 3: zip(*matrix) -> unpacks rows, zip groups the i-th items together
result = [list(col) for col in zip(*matrix)]
print("zip(*matrix) :", result)     # zip(*matrix) : [[1, 4], [2, 5], [3, 6]]

# Print in matrix form
for row in result:
    print(*row)
# 1 4
# 2 5
# 3 6
