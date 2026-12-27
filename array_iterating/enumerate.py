# ITERATING WITH INDEXES USING enumerate()
# NUMPY ARRAYS FROM 0D TO 5D

"""
Definition:

enumerate() is a Python built-in function that allows
you to access both index (position) and value while
iterating through an array, list, or other iterable.

1. Index - Position of an element.
2. Value - Actual element.

Important:
- enumerate() returns index and value.
- By default, indexing starts from 0.
- In multidimensional arrays, enumerate() iterates
  through the first dimension.
"""

import numpy as np


# --------------------------------------------------
# 1. 0D ARRAY
# --------------------------------------------------

arr0 = np.array(34)

print("\n========== 0D ARRAY ==========")

# 0D array is not iterable.
# enumerate() cannot be used directly.


# --------------------------------------------------
# 2. 1D ARRAY
# --------------------------------------------------

arr1 = np.array([10, 20, 30, 40])

print("\n========== 1D ARRAY ==========")

for index, value in enumerate(arr1):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 3. 2D ARRAY
# --------------------------------------------------

arr2 = np.array([
    [1000, 2000, 3000],
    [4000, 5000, 6000]
])

print("\n========== 2D ARRAY ==========")

for index, value in enumerate(arr2):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 4. 3D ARRAY
# --------------------------------------------------

arr3 = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("\n========== 3D ARRAY ==========")

for index, value in enumerate(arr3):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 5. 4D ARRAY
# --------------------------------------------------

arr4 = np.array([
    [
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]]
    ],
    [
        [[9, 10], [11, 12]],
        [[13, 14], [15, 16]]
    ]
])

print("\n========== 4D ARRAY ==========")

for index, value in enumerate(arr4):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 6. 5D ARRAY
# --------------------------------------------------

arr5 = np.array([
    [
        [
            [[1, 2], [3, 4]],
            [[5, 6], [7, 8]]
        ],
        [
            [[9, 10], [11, 12]],
            [[13, 14], [15, 16]]
        ]
    ],
    [
        [
            [[17, 18], [19, 20]],
            [[21, 22], [23, 24]]
        ],
        [
            [[25, 26], [27, 28]],
            [[29, 30], [31, 32]]
        ]
    ]
])

print("\n========== 5D ARRAY ==========")

for index, value in enumerate(arr5):
    print(f"Index is {index} and value is {value}.")


# --------------------------------------------------
# 7. CHECK DIMENSIONS, SHAPE AND SIZE
# --------------------------------------------------

print("\n========== ARRAY INFORMATION ==========")

for arr in [arr0, arr1, arr2, arr3, arr4, arr5]:
    print(f"Dimension: {arr.ndim}, Shape: {arr.shape}, Size: {arr.size}")