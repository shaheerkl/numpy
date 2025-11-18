import numpy as np
from pywin.scintilla.view import PRINTDLGORD

# reshape in numpy
print("RESHAPE")
# reshape () is used to change the shape of an array without changing the data inside
# it can be dimension and rows and columns

# examples
a = np.arange(1,13)
b = a.reshape(3,4)
print(b)                # here we reshaped 12 data into 3/4 2d array

# key point to concentrate while reshaping
# number of elements does not increase or decrease
# if the shape is mismatched it shows error (in a 10 data's we can only reshape into 2/5 cannot do3/4 because3/4 needs 12 elements it is only 10)

# transpose
print("TRANSPOSE")
# in transpose we can change the rows into columns and columns into rows
# in numpy it represent by capital letter .T

# examples
a = np.array([[1,2,3],
              [4,5,6]])
print("original array: ", a)            # 2d array
print("transpose array : ", a.T)        # here row becomes columns


a2=np.array([[1,2,3,4,5]])
print(a2.T)                             # 1d array


# flatten ravel
# both are used to convert multi-dimensional arrays into 1d array or flattened array

# flatten
# used to get a flattened array
# always create a new array
# doesn't create a copy

arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
print("original array: ", arr)
print("reshaped array: ", arr.flatten())


# ravel
# to get a flattened array
# it does not create a new array
# it creates a copy

arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
print("original array: ", arr)
print("ravel array: ", arr.ravel())