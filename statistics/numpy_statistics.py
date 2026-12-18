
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
