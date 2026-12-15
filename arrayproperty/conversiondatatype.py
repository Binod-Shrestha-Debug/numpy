import numpy as np

arr_float=np.array([1.2,3.4,5.6])
print(arr_float.dtype)
new_convert=arr_float.astype(int)
print(new_convert)
print(new_convert.dtype)