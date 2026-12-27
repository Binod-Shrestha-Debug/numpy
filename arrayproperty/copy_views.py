import numpy as np
from numpy import may_share_memory
"""
1. Copy in NumPy
Definition: Copy means creating a completely separate array from the original array. If you change the copied array, the original array will not change.

In simple words: Copy means making a duplicate of something that works independently.

Example: You have one notebook and make a photocopy. If you write something on the photocopy, the original notebook remains unchanged.
2. View in NumPy
Definition: View means creating a new array that shares the same data as the original array. If you change the data through the view, the original array can also change.

In simple words: View means looking at the same data through another window. Both are connected to the same data.

Example: Imagine you and your friend are editing the same Google document. If your friend changes something, you can also see that change.
3. Main difference
Copy	View
Creates a separate array.	Creates another way to access the same data.
Changes do not affect the original.	Changes can affect the original.
Independent data.	Shared data.
Remember this simple trick:
- Copy = Independent (छुट्टै हुन्छ)
- View = Connected (जोडिएको हुन्छ)

"""
# view 
# array1=np.array([1,2,3,4,5,6,7])
# view=array1[2:4]
# print(view)
# view[1]=333 #[3,4]
# print(view)
# print("original:",array1)


# copy

# array2=np.array([1,2,3,4,5,6,7,8,9,0])
# copy_array=array2.copy()
# print(copy_array)
# copy_array[8]=1000
# print(copy_array)
# print(array2)

# may_share_memory
array3=np.array([1,2,3,4,5,6,7,8,9])
view=array3[3:6]
print(view)
copy=array3.copy()
print((copy))
print(may_share_memory(array3,view))
print(may_share_memory(array3,copy))