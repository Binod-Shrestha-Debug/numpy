
import numpy as np

# ==========================================================
# NUMPY STATISTICAL FUNCTIONS
# ==========================================================
# NumPy is a Python library used for numerical calculations,
# mathematical operations, and data analysis.
# ==========================================================

# Creating a NumPy array
marks = np.array([45, 55, 60, 65, 70, 75, 80, 85, 90, 95])

print("Original Marks:", marks)


# ==========================================================
# 1. MEAN
# ==========================================================
# Definition:
# Mean is the average of all values in a dataset.
#
# What this code does:
# It adds all the marks and divides the total by
# the number of students.

mean_value = np.mean(marks)

print("\nMean:", mean_value)


# ==========================================================
# 2. MEDIAN
# ==========================================================
# Definition:
# Median is the middle value of a dataset after sorting.
#
# What this code does:
# It finds the middle mark of the given array.

median_value = np.median(marks)

print("Median:", median_value)


# ==========================================================
# 3. STANDARD DEVIATION (STD)
# ==========================================================
# Definition:
# Standard deviation measures how far data values
# are spread from the mean.
#
# What this code does:
# It calculates how much the marks differ from
# the average mark.

std_value = np.std(marks)

print("Standard Deviation:", std_value)


# ==========================================================
# 4. VARIANCE
# ==========================================================
# Definition:
# Variance measures the average squared distance
# of values from the mean.
#
# What this code does:
# It calculates how widely the marks are distributed.
# Variance is the square of standard deviation.

variance_value = np.var(marks)

print("Variance:", variance_value)


# ==========================================================
# 5. MINIMUM
# ==========================================================
# Definition:
# Minimum is the smallest value in a dataset.
#
# What this code does:
# It finds the lowest mark.

minimum_value = np.min(marks)

print("Minimum:", minimum_value)


# ==========================================================
# 6. MAXIMUM
# ==========================================================
# Definition:
# Maximum is the largest value in a dataset.
#
# What this code does:
# It finds the highest mark.

maximum_value = np.max(marks)

print("Maximum:", maximum_value)


# ==========================================================
# 7. SUM
# ==========================================================
# Definition:
# Sum is the total of all values in a dataset.
#
# What this code does:
# It adds all the marks together.

total_value = np.sum(marks)

print("Total Sum:", total_value)


# ==========================================================
# 8. PERCENTILE
# ==========================================================
# Definition:
# Percentile tells us the value below which a given
# percentage of observations falls.
#
# What this code does:
# It finds the 50th percentile of the marks.
# The 50th percentile is equivalent to the median.

percentile_value = np.percentile(marks, 50)

print("50th Percentile:", percentile_value)


# ==========================================================
# 9. QUANTILE
# ==========================================================
# Definition:
# Quantile divides sorted data into specified proportions.
#
# What this code does:
# It finds the 25%, 50%, and 75% quantiles.

quantile_value = np.quantile(marks, [0.25, 0.50, 0.75])

print("Quantiles:", quantile_value)


# ==========================
# 1. 2D ARRAY
# ==========================
arr2 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("========== 2D ARRAY ==========")
print(arr2)

print("Sum:", np.sum(arr2))
print("Minimum:", np.min(arr2))
print("Maximum:", np.max(arr2))
print("Mean:", np.mean(arr2))
print("Median:", np.median(arr2))
print("Standard Deviation:", np.std(arr2))
print("Variance:", np.var(arr2))
print("Product:", np.prod(arr2))

print("Sum Axis 0:", np.sum(arr2, axis=0))
print("Sum Axis 1:", np.sum(arr2, axis=1))


# ==========================
# 2. 3D ARRAY
# ==========================

arr3 = np.array([
    [[10, 20], [30, 40]],
    [[50, 60], [70, 80]]
])

print("\n========== 3D ARRAY ==========")
print(arr3)

print("Sum:", np.sum(arr3))
print("Minimum:", np.min(arr3))
print("Maximum:", np.max(arr3))
print("Mean:", np.mean(arr3))
print("Median:", np.median(arr3))
print("Standard Deviation:", np.std(arr3))
print("Variance:", np.var(arr3))
print("Product:", np.prod(arr3))

print("Sum Axis 0:", np.sum(arr3, axis=0))
print("Sum Axis 1:", np.sum(arr3, axis=1))
print("Sum Axis 2:", np.sum(arr3, axis=2))


# ==========================
# 3. 4D ARRAY
# ==========================

arr4 = np.array([
    [
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]]
    ],
    [
        [[9, 10], [11, 12]],
        [[13, 14], [15, 16]]
    ]
])

print("\n========== 4D ARRAY ==========")
print(arr4)

print("Sum:", np.sum(arr4))
print("Minimum:", np.min(arr4))
print("Maximum:", np.max(arr4))
print("Mean:", np.mean(arr4))
print("Median:", np.median(arr4))
print("Standard Deviation:", np.std(arr4))
print("Variance:", np.var(arr4))
print("Product:", np.prod(arr4))

print("Sum Axis 0:", np.sum(arr4, axis=0))
print("Sum Axis 1:", np.sum(arr4, axis=1))
print("Sum Axis 2:", np.sum(arr4, axis=2))
print("Sum Axis 3:", np.sum(arr4, axis=3))


# ==========================
# 4. ELEMENT-WISE FUNCTIONS
# ==========================

print("\n========== MATHEMATICAL OPERATIONS ==========")

a = np.array([
    [2, 4],
    [6, 8]
])

print("Original Array:")
print(a)

print("Square:", np.square(a))
print("Square Root:", np.sqrt(a))
print("Absolute:", np.abs(a))
print("Add 5:", np.add(a, 5))
print("Subtract 2:", np.subtract(a, 2))
print("Multiply by 2:", np.multiply(a, 2))
print("Divide by 2:", np.divide(a, 2))
print("Round:", np.round(a / 3, 2))


