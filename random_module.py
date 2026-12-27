import numpy as np
"""
Step-by-step explanation
1. import numpy as np

Imports the NumPy library.

2. np.random.rand(4)

Generates 4 random decimal numbers between 0 and 1.

3. rand =

Stores those random numbers in a variable called rand.

4. print(rand)

Displays the generated numbers.

"""
np.random.seed(10) #A seed is like a starting point for generating random numbers.
rand = np.random.rand(4)
print(rand)

rand2=np.random.rand(2,5)
print(rand2)

rand3=np.random.rand(2,5,3)
print("random3",rand3)

rand4=np.random.rand(2,2,3,1)
print("random4",rand4)


# generates random integers within a specified range
rand_integer=np.random.randint(10,100,size=11)
print("rand_integer",rand_integer)

