import numpy as np
# ==========================================================
# 10. RANGE (PTP)
# ==========================================================
# Definition:
# Range is the difference between the maximum
# and minimum values.
#
# What this code does:
# It calculates the difference between the highest
# and lowest marks.
marks = np.array([45, 55, 60, 65, 70, 75, 80, 85, 90, 95])
range_value = np.ptp(marks)

print("Range:", range_value)


# ==========================================================
# 11. CUMULATIVE SUM (CUMSUM)
# ==========================================================
# Definition:
# Cumulative sum calculates the running total of values.
#
# What this code does:
# It adds each mark to the sum of all previous marks.

cumulative_sum = np.cumsum(marks)

print("Cumulative Sum:", cumulative_sum)


# ==========================================================
# 12. CUMULATIVE PRODUCT (CUMPROD)
# ==========================================================
# Definition:
# Cumulative product calculates the running product
# of values.
#
# What this code does:
# It multiplies each value by the product of
# all previous values.

small_array = np.array([2, 3, 4, 5])

cumulative_product = np.cumprod(small_array)

print("Cumulative Product:", cumulative_product)


# ==========================================================
# 13. AVERAGE
# ==========================================================
# Definition:
# Average calculates the arithmetic mean.
# It can also calculate a weighted average.
#
# What this code does:
# It calculates the average marks.

average_value = np.average(marks)

print("Average:", average_value)


# ==========================================================
# 14. CORRELATION COEFFICIENT
# ==========================================================
# Definition:
# Correlation measures the strength and direction
# of the relationship between two variables.
#
# What this code does:
# It calculates the correlation between study hours
# and student marks.
#
# A value near +1 means strong positive correlation.
# A value near -1 means strong negative correlation.
# A value near 0 means little linear correlation.

study_hours = np.array([1, 2, 3, 4, 5])
student_marks = np.array([40, 50, 60, 70, 80])

correlation = np.corrcoef(study_hours, student_marks)

print("Correlation Matrix:")
print(correlation)


# ==========================================================
# 15. ARGMIN
# ==========================================================
# Definition:
# Argmin returns the index position of the smallest value.
#
# What this code does:
# It identifies the position of the lowest mark.

argmin_value = np.argmin(marks)

print("Index of Minimum Value:", argmin_value)


# ==========================================================
# 16. ARGMAX
# ==========================================================
# Definition:
# Argmax returns the index position of the largest value.
#
# What this code does:
# It identifies the position of the highest mark.

argmax_value = np.argmax(marks)

print("Index of Maximum Value:", argmax_value)


# ==========================================================
# 17. UNIQUE
# ==========================================================
# Definition:
# Unique returns the distinct values in an array.
#
# What this code does:
# It removes duplicate values.

duplicate_data = np.array([10, 20, 20, 30, 30, 40])

unique_values = np.unique(duplicate_data)

print("Unique Values:", unique_values)


# ==========================================================
# 18. HISTOGRAM
# ==========================================================
# Definition:
# Histogram counts how many values fall into
# different numerical intervals (bins).
#
# What this code does:
# It counts how many marks fall into each interval.

histogram_values = np.histogram(marks, bins=5)

print("Histogram Counts:", histogram_values[0])
print("Histogram Bin Edges:", histogram_values[1])


# ==========================================================
# 19. DIFFERENCE (DIFF)
# ==========================================================
# Definition:
# Diff calculates the difference between consecutive values.
#
# What this code does:
# It subtracts each previous value from the next value.

difference = np.diff(marks)

print("Difference:", difference)


# ==========================================================
# 20. AXIS
# ==========================================================
# Definition:
# Axis specifies the direction along which a calculation
# is performed in a multidimensional array.
#
# What this code does:
# axis=0 calculates column-wise results.
# axis=1 calculates row-wise results.

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\n2D Array:")
print(data)

print("Mean along axis 0:", np.mean(data, axis=0))
print("Mean along axis 1:", np.mean(data, axis=1))
