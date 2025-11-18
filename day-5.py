import numpy as np
from numpy import dtype
from numpy.matlib import randn

# random computation
# random computation means using randomness in mathematical or programming operations

# it's heavily used in
#                         1- simulations
#                         2- probability experiments
#                         3- machine learning
#                         4- cryptography
#                         5- games

# 3 random functions
# 1- random.rand()
# 2- random.randn()
# 3- random.randint()


# # random rand randn randint
#
# # random
# # numpy also has lots of ways to create random number arrays
#
# # rand
# # create an array of the given shape and populate it with random samples from a uniform distribution over [0,1]
# # it has only show 0 to 1 value
# # examples
#

a = np.random.rand(2)
print(a)                 # 1d array

a = np.random.rand(3,3)  # rows and columns
print(a)                 # 2d array

# randn

# it return a sample from the standard normal distribution.unlike rand which has uniform
# the number is -n to +n. it has may be minus or positive numbers

x=np.random.randn(2)
print(x)             # 1d array

x = np.random.randn(3,4)
print(x)



# randint
# return random integers from low to high. its integers value.does not include decimal values

a = np.random.randint(1,20)  # a number from 1 to 20 numbers
print(a)

a = np.random.randint(1,100,10) # numbers from 1 to 100 only 10 number

# statistical and math computation with random numbers
print("statistical and math computation with random numbers")
# we also use random numbers for statistical and math computations like mean, mod, median, sum, standard deviation, max&min

# 1- mean()
print("mean")
arr= np.random.randint(1,100,10)
print(arr)
print("mean: ", np.mean(arr))

# 2-mod
print("mod")
arr=np.random.randint(1,100,10)
print(arr)
print("mod: ", np.mod(arr,10))

# 3-median
print("median")
arr=np.random.randint(1,100,10)
print(arr)
print("median: ", np.median(arr))

# 4- sum
print("sum")
arr = np.random.randint(1,100,10)
print(arr)
print("sum: ", np.sum(arr))

# 5- standard deviation
arr = np.random.randint(1,100,10)
print(arr)
print("std dev: ", np.std(arr,))

# 6- max&min
print("min max")
arr = np.random.randint(1,100,10)
print(arr)
print("min: ", np.min(arr))
print("max: ", np.max(arr))


# identity matrix
print("identity matrix")
# identity matrix is a special square matrix where all the main diagonal elements are 1 and all others are 0
# it is create using by np.eye() method
# example
i = np.eye(3,dtype=int)
print(i)

# main things to notice when we create identity matrix
# n= number of rows
# m= number of columns
# k = diagonal offset
# dtype= data type

# create a matrix using by this all
# create matrix with 3 row and 5 cols
print("create matrix with 3 row and 5 cols")
i=np.eye(3,5, k=1, dtype=int)
print(i)
