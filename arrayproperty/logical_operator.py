import numpy as np

# # Creating two Boolean arrays
# a = np.array([True, True, False, False])
# b = np.array([True, False, True, False])

# # 1. Logical AND: True only when both conditions are True
# print("Logical AND:", np.logical_and(a, b))

# # 2. Logical OR: True when at least one condition is True
# print("Logical OR:", np.logical_or(a, b))

# # 3. Logical NOT: Reverses True to False and False to True
# print("Logical NOT:", np.logical_not(a))


# manually
# Creating an array of student scores
scores = np.array([45, 67, 88, 39])

# 1. Comparison Operator (>=)
# Checks which students scored 50 or above
print("Scores >= 50:", scores >= 50)


# 2. Logical AND (&)
# Checks which students satisfy BOTH conditions:
# Score must be greater than or equal to 50
# AND score must be greater than 70
print("AND Operator:", (scores >= 50) & (scores > 70))


# 3. Logical OR (|)
# Checks which students satisfy AT LEAST ONE condition:
# Score must be greater than or equal to 50
# OR score must be greater than 70
print("OR Operator:", (scores >= 50) | (scores > 70))


# 4. Logical NOT (~) with OR
# First, ~(scores >= 50) reverses the first condition
# Then | checks whether either condition is True
print("NOT with OR:", ~(scores >= 50) | (scores > 70))

print("not with and",~(scores >= 50) & (scores > 70))