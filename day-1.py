from random import randint

import numpy as np
#
#
# #   ARRAYS
#
# # arrays is the  multi dimensional container for data of the same type
# # it more efficient than arrays
# # 3 type of arrays
# #                 1- 1 dimensional
# #                 2- 2 dimensional
# #                 3- 3 dimensional
# #
# # 1 dimensional arrays
# #  * it has only one axis
# #   write inside []brackets
#
# # example
# a = np.array([1,2,3,4,5])
# print(a)
#
# # 2 dimensional
# # it has two axis(rows and columns)
# # write inside two [] brackets
# #
# # example
#
# a = np.array([[1,2,3], [4,5,6]])
# print(a)
#
# # THREE DIMENSIONAL
#
#  # *has three axis(depth, rows, colomns)
#  # * write inside 3 []brackets
#
# # difference between 1d and 2d arrays
# # 1D                                        2D
# # * one axis                              * two axis(row,colomns)
# # * one dimnsional                        * two dimensional
# # * use for simple data(mark,score)       * use for tabular data
#
#
# # numpy data types
#
# # int - number
# # float - decimal value
# # complex number - eg:- 1+2j
# # boolean - true or false value
# # string - text
#
# # integers
#
# a= np.array([[1,2,3], [4,5,6]])
# print(a, a.dtype)
#
# #float
#
# a = np.array([[1.2,3.2], [4.5,6.5]])
# print(a, a.dtype)
#
# # complex
# a = np.array([1+2j, 3+4j])
# print(a, a.dtype)
#
# # boolean
# a = np.array([True, False])
# print(a, a.dtype)
#
# # string
#
# a = np.array(['apple', "mango"])
# print(a, a.dtype)
#
# # how to convert a data type into another
# # use .astype
# a = np.array([[1.2,3.2], [4.2,5.2]])
# b  = a.astype(int)
# print(b, b.dtype) #convert float into int
#
# # ARRAY ATTRIBUTES
# # 1- .ndim :- to get the numb er of dimension
# # 2- .shape:- to get the type representing the dimension
# # 3- .size :- to get the total number of elements
# # 4- .dtype:- to get the data type
# # 5- .itemsize:- to get the size of an element
# # 6- .nbytes :- get the total memory consumed by the array
# # 7- .t(transpose):- get the transpose of the array
# # 8- .reshape :- to change the shape of array
#
# # .ndim
# a =  np.array([[1,3], [4,2]])
# print(a.ndim)
#
# # .shape
# a=np.array([[1,3], [4,2]])
# print(a.shape)
#
# # .size
# a= np.array([[1,3], [4,2]])
# print(a.size)
#
# #.dtype
# a = np.array([[1,3], [4,2]])
# print(a.dtype)
#
# #itemsize
# a = np.array([[1,3], [4,2]])
# print(a.itemsize)
#
# #nbytes
# a = np.array([[1,3], [4,2]])
# print(a.nbytes)
#
# #.t(transpose)
# a=np.array([[1,3], [4,2]])
# print(a.T)
#
# # reshape
#
# a = np.array([[1,3,5], [4,2,6]])
# print(a,a.reshape,(3,2))
#
# # ARRAY FUNCTIONS
# # 1- array()
# # 2- arrange()
# # 3- zeros
# # 4- ones
#
# # arrange()
# # used to create array from python list tuple opr other sequence
# a =np.array([1,2,3,4,5,6])
# print(a)
#
# # arrange()
# # used to create values like python range (start:stop:step)value
# a = np.arange(5)
# print(a)  #start value
#
# # a = np.arange([2,10])
# # print(a)   #start, stop value
#
# a = np.arange(1, 10,2)
# print(a)      # strat stop step value
# # it has also index like python
#
# # 3 -zeros
# # create array filled with zeros
# a = np.zeros(5)
# print(a)                       # 1d array of zeros
# # a = np.zeros(3,3)
# # print(a)                       # 2d array of zeros
#
# # 4 - ones
# # create array filled with ones
# a = np.ones(5)
# print(a)                     #1d arrays with ones
# a = np.ones(3,3)
# print(a)                     #2d array with zeros
#
#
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
