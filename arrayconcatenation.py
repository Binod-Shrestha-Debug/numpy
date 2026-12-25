import numpy as np

# arr_concatenate1 = np.array([1,2,3,4,5,6,7])
# arr_concatenate2 = np.array([8,9,10,11,12,13,14])

# print(np.concatenate((arr_concatenate1, arr_concatenate1)))
# print(np.concatenate((arr_concatenate1, arr_concatenate2)))
# print(np.dtype)
# dtype1=np.concatenate((arr_concatenate1, arr_concatenate2))
# print(dtype1.dtype)
# print(type(dtype1))
# # a=(4)
# # b=(5)
# # print(np.concatenate((a,b))) because zero dimensional does not concatenate.

# concatenate_axis1=np.array([[1,2],[3,4]])
# concatenate_axis2=np.array([[5,6],[8,9]])

# joined=np.concatenate((concatenate_axis1,concatenate_axis2),axis=0)
# joined1=np.concatenate((concatenate_axis1,concatenate_axis2),axis=1)
# print(joined)
# print(joined1)
# # 
# concatenate_axis11=np.array([[1,2],[3,4]])
# concatenate_axis22=np.array([[5,6]])

# joined2=np.concatenate((concatenate_axis11,concatenate_axis22),axis=0)
# print(joined2)

a=np.array([[1,2],[3,4]])
b=np.array([[10,20],[30,40]])
combined=np.concatenate((a,b),axis=1)
combined1=np.concatenate((a,b),axis=0)#it gives error because we need same position.
print(combined)
# print(combined1)
print("vertical stack:",np.vstack((a,b)))
print("horizontal stack:",np.hstack((a,b)))


