import numpy as np
# 1d array
number1 = np.array([10, 20, 30, 40, 50])
number2 = np.array([15, 20, 25, 40, 60])

# Equal to: Checks whether corresponding elements are equal.
print("Equal:", number1 == number2)

# Not equal to: Checks whether corresponding elements are different.
print("Not Equal:", number1 != number2)

# Greater than: Checks whether number1 elements are greater than number2.
print("Greater:", number1 > number2)

# Less than: Checks whether number1 elements are smaller than number2.
print("Less:", number1 < number2)

# Greater than or equal to: Checks whether number1 is greater than or equal to number2.
print("Greater or Equal:", number1 >= number2)

# Less than or equal to: Checks whether number1 is smaller than or equal to number2.
print("Less or Equal:", number1 <= number2)

# 2d array
number1 = np.array([[10, 20, 30],
                    [40, 50, 60]])

number2 = np.array([[15, 15, 25],
                    [35, 55, 55]])
print(number1 > number2)

# built in comparisons operators
# Creating two NumPy arrays
a = np.array([10, 20, 30, 40])
b = np.array([10, 25, 30, 50])

# 1. Equal: Checks whether elements are equal
print("Equal:", np.equal(a, b))

# 2. Not Equal: Checks whether elements are different
print("Not Equal:", np.not_equal(a, b))

# 3. Greater: Checks whether elements in a are greater than b
print("Greater:", np.greater(a, b))

# 4. Less: Checks whether elements in a are smaller than b
print("Less:", np.less(a, b))

# 5. Greater Equal: Checks whether elements in a are greater than or equal to b
print("Greater Equal:", np.greater_equal(a, b))

# 6. Less Equal: Checks whether elements in a are smaller than or equal to b
print("Less Equal:", np.less_equal(a, b))