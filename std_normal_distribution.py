import numpy as np
"""
1. Definition
A Standard Normal Distribution is a type of probability distribution where most values are concentrated around the centre (0), and fewer values appear as we move away from the centre.

It has two important properties:
- Mean (μ) = 0: The average value is zero.
- Standard deviation (σ) = 1: Values typically spread around the mean by one unit.
In NumPy, we can generate standard normally distributed random numbers using:
"""
np.random.seed(10)
sample=np.random.randn(5)
print(sample)

print("rand2",np.random.randn(3,1))
print("rand3",np.random.randn(3,2,4))
print("rand4",np.random.randn(2,2,3,4))

# random choice
items=["appple","Banana","mango"]
print(np.random.choice(items,size=20))


# 1. Shuffle – Definition
# The original array has been rearranged.

# Important
#  shuffle() modifies the original array directly.
# np.random.shuffle() randomly changes the order of elements in the original array.
arr = np.array([10, 20, 30, 40, 50])

np.random.shuffle(arr)

print(arr)

"""
# 2. Permutation - Definition
# np.random.permutation() randomly rearranges elements but returns a new array. The original array remains unchanged.
# """
arr1 = np.array([10, 20, 30, 40, 50])

new_arr = np.random.permutation(arr1)

print("Original:", arr1)
print("Permutation:", new_arr)

