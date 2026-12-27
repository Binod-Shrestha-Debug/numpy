# ITERATING WITH INDEXES USING np.ndenumerate()
# NUMPY ARRAYS FROM 0D TO 5D

"""
Definition:

np.ndenumerate() is a NumPy function that allows you
to iterate through every individual element of an array.

It returns:

1. Index - Complete position of an element.
2. Value - Actual element.

Important:
- It returns a tuple of indexes.
- It accesses individual elements.
- It works with multidimensional arrays.
- 0D arrays are also supported.
"""

import numpy as np


# --------------------------------------------------
# 1. 0D ARRAY
# --------------------------------------------------

arr0 = np.array(34)

print("\n========== 0D ARRAY ==========")

for index, value in np.ndenumerate(arr0):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 2. 1D ARRAY
# --------------------------------------------------

arr1 = np.array([10, 20, 30, 40])

print("\n========== 1D ARRAY ==========")

for index, value in np.ndenumerate(arr1):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 3. 2D ARRAY
# --------------------------------------------------

arr2 = np.array([
    [1000, 2000, 3000],
    [4000, 5000, 6000]
])

print("\n========== 2D ARRAY ==========")

for index, value in np.ndenumerate(arr2):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 4. 3D ARRAY
# --------------------------------------------------

arr3 = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("\n========== 3D ARRAY ==========")

for index, value in np.ndenumerate(arr3):
    print(f"Index is {index} and value is {value}.")



