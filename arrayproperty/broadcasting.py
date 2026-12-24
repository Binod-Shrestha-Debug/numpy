
import numpy as np

# 0D: Scalar broadcasting
a = np.array(10)
b = np.array([1, 2, 3])
print("0D + 1D:", a + b)


# 1D: Two arrays
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
print("1D + 1D:", a + b)


# 2D: 2D array and 1D array
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
b = np.array([1, 2, 3])
print("2D + 1D:")
print(a + b)


# 2D: Column array and row array
a = np.array([[10], [20], [30]])
b = np.array([[1, 2, 3, 4]])
print("2D + 2D:")
print(a + b)


# 3D: 3D array and 1D array
a = np.ones((2, 2, 3))
b = np.array([10, 20, 30])
print("3D + 1D:")
print(a + b)


# 4D: 4D array and 1D array
a = np.ones((2, 3, 2, 4))
b = np.array([10, 20, 30, 40])
print("4D + 1D:")
print(a + b)


# Checking array shapes
print("Shape of a:", a.shape)
print("Shape of b:", b.shape)
print("Result shape:", (a + b).shape)
