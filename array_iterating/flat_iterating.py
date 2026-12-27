import numpy as np
array1=np.array([[1,2,3],[4,5,6]])
for singleline1 in array1.flat:
    print("singleline1",singleline1)

"""
output:
singleline2 1
singleline2 2
singleline2 3
singleline2 4
singleline2 5
singleline2 6
"""

# flat in 2d 
array2=np.array([[1,2,3],[4,5,6]])
for singleline2 in array2.flat:
    print("singleline2",singleline2,end=" ")

# flat in 3d

array3 = np.array([
    [[1,2,3], [4,5,6]],
    [[7,8,9], [10,11,12]]
])
for single3 in array3.flat:
    print(single3,end=" ")

# 4d using flat
array4 = np.array([
    [
        [[1,2,3], [4,5,6]],
        [[7,8,9], [10,11,12]]
    ],
    [
        [[13,14,15], [16,17,18]],
        [[19,20,21], [22,23,24]]
    ]
])
for single4 in array4.flat:
    print(single4,end=" ")

# 5d row iterating

array5 = np.array([
    [
        [
            [[1, 2, 3], [4, 5, 6]],
            [[7, 8, 9], [10, 11, 12]]
        ],
        [
            [[13, 14, 15], [16, 17, 18]],
            [[19, 20, 21], [22, 23, 24]]
        ]
    ],
    [
        [
            [[25, 26, 27], [28, 29, 30]],
            [[31, 32, 33], [34, 35, 36]]
        ],
        [
            [[37, 38, 39], [40, 41, 42]],
            [[43, 44, 45], [46, 47, 48]]
        ]
    ]
])
for single5 in array5.flat:
    print(single5,end=" ")
