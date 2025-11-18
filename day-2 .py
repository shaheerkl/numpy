import numpy as np
from numpy.ma.core import minimum, argmax

# day two
# array operations and indexing

# INDEXING
# indexing means accessing a specific elements of an array using their position like python
# in numpy index start from 0
# we use indexing in both 1d and 2d arrays

# indexing in 1d array
# examples

a = np.array([1,2,3,4,5])
print(a[0])  # first element
print(a[3])  # fourth element
print(a[-1]) # last element
print(a[0:3]) # first to fourth element in this it shows only the element before the number

# 2d array indexing
# in 2d array we want to add rows and columns value
# examples

arr2 = np.array([[1,2,3,4],[5,6,7,8],[10,11,12,13]])
print(arr2[0,0])       # row-0, col-0, ans - 1
print(arr2[1,2])       # row-1, col-2 , ans-6
print(arr2[1:2])       # 2nd elements


# slicing in numpy

# slicing means extracting sub-arrays from an array
# syntax has [start:stop:step] like python

# examples
arr1 = np.array([[1,2,3],[4,5,6]])
print(arr1[0:1,])  # first row and elements
print(arr1[0:2, 1:3])  # row 0-1 and column1-2m . means first two rows 2nd and 3rd elements
print(arr1[0:3, 2:3])  # last elements in each rows

# broadcasting

# it allows operations on arrays of different shapes
# examples
# + in broadcasting
a1 = np.array([1,2,3])
a2= np.array([4,5,6])
a3=a1+a2
print(a3)     # here each row will do addition and get the result wg for 1 +4 like that


# broadcasting in numpy

# broadcasting allows operations on arrays of different shapes like arithmetic operations like + - * /

# - in broadcasting
a1 = np.array([6,5,4])
a2 = np.array([1,2,3])
a3= a1-a2
print(a3)

# * in broadcasting
a1 = np.array([1,2,3])
a2 = np.array([4,5,6])
a3=a1*a2
print(a3)

# / in broadcasting
a1 = np.array([10,20,30])
a2 = np.array([2,5,3])
a3=  a1/a2
print(a3)

# element wise operations in numpy
# it means performing operations on each element of arrays individually
# it's done in arithmetic, mathematical, comparison, and logical operators

# arithmetic operations
a = np.array([1,2,3])
b = np.array([4,5,6])
print(a+b)      # adding
print(a-b)      # minus
print(a*b)      # multiplication
print(a/b)      # division
print(a//b)     # modulus
print(a**2)     # square

# mathematical functions
x = np.array([0, np.pi/2,np.pi])
print(np.sin(x))        # sin
print(np.cos(x))        # cos
print(np.tan(x))        # tan
print(np.sqrt(x))       #
print(np.exp(x))        # exponential
print(np.log(x))

# comparison operations

a = np.array([1,2,3,4])
b = np.array([2,2,2,2])
print(a>b)      # a greater than b
print(a<b)      # a less than b
print(a<=b)     # a greater than or equal to b
print(a>=b)     # a less than or equal to b

# logical operations

x = np.array([True,False,True])
y = np.array([False,False,True])
print(np.logical_and(x,y))      # and
print(np.logical_not(x))        # not
print(np.logical_or(x,y))      # or


# min(),max(),argmin(),argmax()

# min()
# used to get the min value in the array
# it also used in row wise or column wise

a = np.array([[3,5,7],
              [9,11,13]])
print(a.min())              # overall minimum
print(a.min(axis=0))        # column wise minimum  3in 1st col,1 in 2nd col, 2 in 3rd col
print(a.min(axis=1))        # row wise minimum  2,1

# max()
# used to find the maximum value in the array
a = np.array([[10,20,30],
              [40,50,60]])
print(a.max())              # overall maximum-210
print(a.max(axis=0))        # max of each column
print(a.max(axis=1))        # max of each row

# argmin()
# used to get index of the minimum value
a1= np.array([[1,2,3]])
print(a1.argmin())              # 1d array

a2 = np.array([[10,20,30],
               [40,50,60]])
print(a2.argmin())                          # Index of min value
print(a2.argmin(axis=0))                    # row index of min in each column
print(a2.argmin(axis=1))                    # col index of min in each row


# argmax()
# used to get the index of the maximum value
a = np.array([1,2,3,4,5])
print(a.argmax())               # 1d array


b = np.array([[10,20,30],[40,50,60]])
print(b.argmax())                       #index of max value
print(b.argmin(axis=0))                 # row index of  max in each column
print(b.argmin(axis=1))                 # column index  of max in each row


