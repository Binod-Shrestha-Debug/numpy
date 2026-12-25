"""
You can understand transpose by checking the original shape and transposed shape.
- Original shape (2, 3) means 2 rows and 3 columns.
- Transposed shape (3, 2) means 3 rows and 2 columns.
Here is everything in one Python file with comments and without output statements for expected results.
"""
import numpy as np

# ==================================================
# TRANSPOSE MATRIX IN NUMPY
# ==================================================

# Definition:
# Transpose converts rows into columns and columns into rows.
# It swaps the axes of an array.


# Example 1: Using .T

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("Original Matrix:")
print(a)

print("Original Shape:", a.shape)

print("Transpose Matrix:")
print(a.T)

print("Transpose Shape:", a.T.shape)


# Explanation:
# Original matrix:
# Row 1 = [1, 2, 3]
# Row 2 = [4, 5, 6]
#
# Original shape = (2, 3)
# 2 rows and 3 columns.
#
# After transpose:
# Column 1 becomes Row 1 = [1, 4]
# Column 2 becomes Row 2 = [2, 5]
# Column 3 becomes Row 3 = [3, 6]
#
# Transposed shape = (3, 2)
# 3 rows and 2 columns.


# ==================================================
# EXAMPLE 2: USING np.transpose()
# ==================================================

b = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

print("Original Matrix:")
print(b)

print("Original Shape:", b.shape)

print("Transpose Matrix:")
print(np.transpose(b))

print("Transpose Shape:", np.transpose(b).shape)


# Explanation:
# Original shape = (3, 2)
# 3 rows and 2 columns.
#
# After transpose:
# Original columns become rows.
# Original rows become columns.
#
# Transposed shape = (2, 3)


# ==================================================
# HOW TO IDENTIFY ROWS AND COLUMNS
# ==================================================

# array.shape gives the dimensions of an array.
#
# For a 2D array:
# First number = Number of rows.
# Second number = Number of columns.
#
# Example:
# shape = (2, 3)
# 2 = Rows
# 3 = Columns
#
# After transpose:
# shape = (3, 2)
# 3 = Rows
# 2 = Columns


# ==================================================
# IMPORTANT DIFFERENCE
# ==================================================

# .T:
# Short method for transposing an array.

# np.transpose():
# Function used to transpose an array.

# Both methods give the same result for a 2D matrix.