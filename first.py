# dimensional arrays in python/numpy
# => it is a collection of elements arranged in one or more dimensions i.e rows*columns
# type are:1.one dimensional array, two dimensional array,three dimensional array,multi-dimensional array

# define array=>an array is a data structure that stores multiple values of the same data type in a single variable

# example of array
import numpy as np
# numbers=np.array([10,20,30,40,50])
# print(numbers)
# print(type(numbers))

# numbers2=np.array(["binod",1.33,3,2j])
# print(numbers2)


# d1_array=np.array([10,20,20,30,40])
# print(d1_array)
# print(d1_array[3])


d2_array=np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [11,22,33],
    [33,44,55]
])
print(d2_array)
print(d2_array[1,2])
print(d2_array[2,2])
print(d2_array[3,0])
print(d2_array[4,2])
print(d2_array[0,0])
print("Dimensions:", d2_array.ndim)
print("Size:", d2_array.size)
print("Shape:", d2_array.shape)

# d3_array=np.array([
#     [0
#       [1,2,3],
#       [4,5,6],
#       [6,7,8] 
#     ],
#     [
#         [11,22,33],
#         [44,55,66],
#         [77,88,99]

#     ],
#      [
#             [113,223,333],
#             [443,553,663],
#             [773,883,993]
    
#         ],
# ])
# print(d3_array)
# # d3_array[layer, row, column]
# print(d3_array[0, 0, 0])  # 1
# print(d3_array[0, 1, 2])  # 6
# print(d3_array[1, 0, 1])  # 22
# print(d3_array[1, 2, 2])  # 99
# print(d3_array[2, 1, 1])  # 553
# print(d3_array[2, 2, 2])  # 993
# print("Dimensions:", d3_array.ndim)
# print("Size:", d3_array.size)
# print("Shape:", d3_array.shape)