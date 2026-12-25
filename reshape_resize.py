import numpy as np

# ==================================================
# 1. RESHAPE IN NUMPY
# ==================================================
# Definition:
# Reshape changes the dimensions or structure of an array
# without changing the original data or total number of elements.

# Example 1: 0D to 1D
reshaping = np.array(45)

print(reshaping.reshape(1,))

# Output: [45]
# Explanation:
# np.array(45) creates a 0D array.
# reshape(1,) converts it into a 1D array containing one element.


# Example 2: 1D to 2D
reshaping2 = np.array([1, 2, 3, 4])

print(reshaping2.reshape(2, 2))

# Output:
# [[1 2]
#  [3 4]]
#
# Explanation:
# reshape(2,2) means 2 rows and 2 columns.
# Total elements = 2 * 2 = 4.


# Example 3: 1D to 3D
reshaping3 = np.array([1, 2, 3, 4, 5, 6, 7, 8])

print(reshaping3.reshape(2, 2, 2))

# Output:
# [[[1 2]
#   [3 4]]
#
#  [[5 6]
#   [7 8]]]
#
# Explanation:
# reshape(2,2,2) means:
# 2 layers, 2 rows and 2 columns.
# Total elements = 2 * 2 * 2 = 8.


# Example 4: 1D to 3D
reshaping4 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 22])

print(reshaping4.reshape(2, 3, 2))

# Output:
# [[[ 1  2]
#   [ 3  4]
#   [ 5  6]]
#
#  [[ 7  8]
#   [ 9 10]
#   [11 22]]]
#
# Explanation:
# reshape(2,3,2) means:
# 2 layers, 3 rows and 2 columns.
# Total elements = 2 * 3 * 2 = 12.


# ==================================================
# 2. FLATTEN IN NUMPY
# ==================================================
# Definition:
# Flatten converts a multidimensional array (2D, 3D, etc.)
# into a single-dimensional (1D) array.
#
# Important:
# flatten() returns a copy, so changes to the flattened
# array do not affect the original array.


print("Flatten:", reshaping.flatten())
# Output: [45]

print("Flatten:", reshaping2.flatten())
# Output: [1 2 3 4]

print("Flatten:", reshaping3.flatten())
# Output: [1 2 3 4 5 6 7 8]

print("Flatten:", reshaping4.flatten())
# Output: [1 2 3 4 5 6 7 8 9 10 11 22]


# ==================================================
# 3. RESIZE IN NUMPY
# ==================================================
# Definition:
# Resize changes the shape and size of an array.
#
# Unlike reshape(), resize() can increase or decrease
# the number of elements.
#
# If more elements are required, NumPy repeats the
# original array values.
# If fewer elements are required, extra values are removed.


resize1 = np.array([1, 2, 3, 4, 5, 6, 7])


# Example 1: Resize into 2D
print(np.resize(resize1, (2, 3)))

# Output:
# [[1 2 3]
#  [4 5 6]]
#
# Explanation:
# 2 rows * 3 columns = 6 elements.
# Original array has 7 elements.
# The last element (7) is removed.


# Example 2: Resize into 2D
print(np.resize(resize1, (5, 3)))

# Output:
# [[1 2 3]
#  [4 5 6]
#  [7 1 2]
#  [3 4 5]
#  [6 7 1]]
#
# Explanation:
# 5 rows * 3 columns = 15 elements.
# Original array has only 7 elements.
# NumPy repeats the original values to fill 15 positions.


# Example 3: Resize into 1D
print(np.resize(resize1, 6))

# Output: [1 2 3 4 5 6]
#
# Explanation:
# Original array has 7 elements.
# New array requires only 6 elements.
# The last element is removed.


# Example 4: Resize into 1D
print(np.resize(resize1, 8))

# Output: [1 2 3 4 5 6 7 1]
#
# Explanation:
# Original array has 7 elements.
# New array requires 8 elements.
# NumPy repeats the first element to fill the extra position.


# Example 5: Resize into 3D
print(np.resize(resize1, (2, 3, 4)))

# Output:
# [[[1 2 3 4]
#   [5 6 7 1]
#   [2 3 4 5]]
#
#  [[6 7 1 2]
#   [3 4 5 6]
#   [7 1 2 3]]]
#
# Explanation:
# 2 layers * 3 rows * 4 columns = 24 elements.
# Original array has only 7 elements.
# NumPy repeats the original values to fill 24 positions.


# ==================================================
# 4. DIFFERENCE BETWEEN RESHAPE, FLATTEN AND RESIZE
# ==================================================
#
# RESHAPE:
# Changes the arrangement of an array.
# Total number of elements must remain the same.
#
# FLATTEN:
# Converts a multidimensional array into a 1D array.
# Returns a copy.
#
# RESIZE:
# Changes both shape and number of elements.
# Repeats values when increasing the size.
# Removes extra values when decreasing the size.
#
# ==================================================