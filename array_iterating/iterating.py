import numpy as np

fruits=np.array(['apple','banana','orange','mango'])
for fruit in fruits:
    print(fruit)

# 2d row iterating
array2=[[45,55,66,77],[88,99,00,11]]
for row2 in array2:
    print("row2",row2)

# iterating 3d row
array3 = np.array([
    [[1,2,3], [4,5,6]],
    [[7,8,9], [10,11,12]]
])

for row3 in array3:
    print("row3",row3)


# 4d row iterating 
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

for row4 in array4:
    print("row3",row4)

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
for r5 in array5:
    print("row5",r5)


