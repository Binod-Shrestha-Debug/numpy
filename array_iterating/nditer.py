import numpy as np
# 0d array
arr0 = np.array(34)

for d0 in np.nditer(arr0, op_flags=['readwrite']):
    d0[...] = d0**3
    print("Modifiedi:", arr0)
print("Modified:", arr0)

# 1d nditer

arr1=np.array([1,2,3])
for d1 in np.nditer(arr1,op_flags=["readwrite"]):
    d1[...]=d1*5
    print("modified1",arr1)
print("Modifiedi:", arr1)

# nditer in 2d
arr2=np.array([[2,3],[4,5]])
for d2 in np.nditer(arr2, op_flags=['readwrite']):
    d2[...]=d2+5
    print("modified2",arr2)
print("modifiedi",arr2)

# 3d in nditer
arr3=np.array([
    [[1,2],[3,4]],
    [[5,6],[7,8]],
])
for d3 in np.nditer(arr3,op_flags=["readwrite"]):
    d3[...]=d3+1
    print("modified3",arr3)
print("modifiedi",arr3)

# 4d nditer

arr4 = np.array([
    [
        [[1,2],[3,4]],
        [[5,6],[7,8]]
    ],
    [
        [[10,11],[12,13]],
        [[14,15],[16,17]]
    ]
])

for d4 in np.nditer(arr4, op_flags=['readwrite']):
    d4[...] = d4 - 1

    print("Modified4:", arr4)
print("Modifiedi:", arr4)