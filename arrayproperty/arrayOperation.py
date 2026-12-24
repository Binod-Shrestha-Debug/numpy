import numpy as np

# Creating two NumPy arrays containing numbers
number1 = np.array([100, 200, 300, 400])
number2 = np.array([900, 800, 700, 600])


# 1. ADDITION (+)
# Adds the corresponding elements of both arrays.
# Example: 100 + 900 = 1000
print("Sum:", number1 + number2)


# 2. SUBTRACTION (-)
# Subtracts each element of number2 from the corresponding element of number1.
# Example: 100 - 900 = -800
print("Difference:", number1 - number2)


# 3. MULTIPLICATION (*)
# Multiplies the corresponding elements of both arrays.
# Example: 100 * 900 = 90000
print("Multiply:", number1 * number2)


# 4. DIVISION (/)
# Divides each element of number1 by the corresponding element of number2.
# Example: 100 / 900 = 0.1111
print("Divide:", number1 / number2)


# 5. POWER (**)
# Raises each element of number1 to the power of the corresponding element of number2.
# Example: 100 ** 900 means 100 raised to the power of 900.
print("Power:", number1 ** number2)


# 6. FLOOR DIVISION (//)
# Divides the elements and rounds the result down to the nearest integer.
# Example: 100 // 900 = 0
print("Floor Division:", number1 // number2)


# 7. MODULUS (%)
# Returns the remainder after dividing corresponding elements.
# Example: 100 % 900 = 100
print("Modulus:", number1 % number2)


# 8. SQUARE ROOT (np.sqrt)
# Calculates the square root of every element in the array.
# Example: Square root of 100 = 10
print("Square Root:", np.sqrt(number1))


# 9. SQUARE (np.square)
# Multiplies every element by itself.
# Example: 100 * 100 = 10000
print("Square:", np.square(number1))


# 10. MAXIMUM (np.maximum)
# Compares corresponding elements and returns the larger value.
# Example: Between 100 and 900, the maximum is 900.
print("Maximum:", np.maximum(number1, number2))


# 11. MINIMUM (np.minimum)
# Compares corresponding elements and returns the smaller value.
# Example: Between 100 and 900, the minimum is 100.
print("Minimum:", np.minimum(number1, number2))


# 12. MEAN (np.mean)
# Calculates the average of all elements in the array.
# Example: (100 + 200 + 300 + 400) / 4 = 250
print("Mean:", np.mean(number1))


# 13. SUM (np.sum)
# Adds all elements of the array and returns their total.
# Example: 100 + 200 + 300 + 400 = 1000
print("Total Sum:", np.sum(number1))


# Creating a new array containing decimal numbers
numbers = np.array([10.2, 10.5, 10.7, 20.3, 20.8])


# 14. ROUND (np.round)
# Rounds each decimal number to the nearest integer.
# Example: 10.2 becomes 10 and 10.7 becomes 11.
print("Round:", np.round(numbers))


# 15. CEIL (np.ceil)
# Always rounds each number up to the smallest integer greater than or equal to it.
# Example: 10.2 becomes 11 and 10.7 becomes 11.
print("Ceil:", np.ceil(numbers))


# 16. FLOOR (np.floor)
# Always rounds each number down to the largest integer less than or equal to it.
# Example: 10.7 becomes 10 and 20.8 becomes 20.
print("Floor:", np.floor(numbers))


marks=np.array([4,5,6,7,8])
result=marks+9
print("result:",result)