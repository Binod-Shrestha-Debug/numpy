
import numpy as np

# Student marks in three subjects
marks = np.array([
    [80, 70, 90],
    [60, 85, 75],
    [90, 95, 85]
])

# Total of all elements
print("Total:", np.sum(marks))

# Sum column-wise i.e axis=0
print("Sum axis 0:", np.sum(marks, axis=0))

# Sum row-wise i.e axis=1
print("Sum axis 1:", np.sum(marks, axis=1))

# Average column-wise
print("Mean axis 0:", np.mean(marks, axis=0))

# Average row-wise
print("Mean axis 1:", np.mean(marks, axis=1))

# Maximum column-wise
print("Max axis 0:", np.max(marks, axis=0))

# Maximum row-wise
print("Max axis 1:", np.max(marks, axis=1))

# Minimum column-wise
print("Min axis 0:", np.min(marks, axis=0))

# Minimum row-wise
print("Min axis 1:", np.min(marks, axis=1))
