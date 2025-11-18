

import numpy as np
from pywin.Demos.app.customprint import PRINTDLGORD

# concatenation in numpy
# it joins the 2 arrays an existing axis
# example
print("concatenate")
a = np.array([[1,2,3],
              [4,5,6]])
b = np.array([[7,8,9],                  # 2d array
              [10,11,12]])
c=np.concatenate([a,b], axis=0)
print(c)

a = np.array([1,2,3])
b = np.array([4,5,6])
c=np.concatenate([a,b])
print(c)

# stacking on numpy
print(" stacking on numpy")
# stacking means joining multiple arrays along a new axis
# it joins the arrays on a new axis

# numpy provides stacking functions like
# - np.stack()
# - np.hstack()
# - np.vstack()
# - np.dstack()
# - np.column_stack()
# - np.row_stack()

# np.stack()
print("np.stack()")
# join a sequence of arrays along a new axis
# example()
a =np.array([1,2,3])
b=np.array([4,5,6])
np.stack((a,b))
c = np.stack((a,b), axis=0)             # axis=0 means stack row wise
d = np.stack((a,b), axis=1)             # axis=1 means stack col wise
print(c,d)


# h stack() or horizontal stack
print("h stack()")
# joins arrays in a row_wise or horizontally
# example
a = np.array([1,2,3])
b = np.array([4,5,6])
c= np.hstack((a,b))
print(c)


# vstack() or vertical stack
# it means joins arrays in a col-wise manner or vertically one below another
# example
print("v stack()")
a = np.array([1,2,3])
b = np.array([4,5,6])
c = np.vstack((a,b))
print(c)

# d stack() or depth stack
# joins the array along the depth or 3rd axis
# example
print("d stack()")
a =np.array([1,2,3])
b = np.array([4,5,6])
c = np.dstack((a,b))
print(c)


# column stack()
# it used for stacks 1d array into 2d arrays
# print("column stack()")
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# c = np.column_stack((a,b))
# print(c)


# row stack()
# it stack arrays as rows
print("row stack()")
a = np.array([1,2,3])
b = np.array([4,5,6])
c = np.row_stack((a,b))
print(c)


# splitting in numpy
print("splitting in numpy")
# splitting means dividing one array into multiple sub-arrays
# it's the opposite of stacking
# stacking - joining arrays
# splitting - splitting arrays into sub-arrays

# there are 5 types of split
# 1- np.split()
# 2- np.array_split()
# 3- np.hsplit()
# 4- np.vsplit()
# 5- np.dsplit()

# 1- np.split()
# split an array into equal parts
# doesn't allow unequal split
# example
print("split()")
a = np.arange(1,11)
print("original array: ", a)

# spliting
split=np.split(a,2)                     # 2 indicates split into 2 equal parts
print(split)


# np.array_split()
# it's more flexible. it allows unequal split
# example
print(".array_split")
a = np.arange(1,11)
split= np.array_split(a,3)
print(split)


# np.hsplit()
# it works on 2d
# print(arrays)it split col wise
print("h.split()")
a = np.array([[1,2,3,4],
              [5,6,7,8]])
split= np.hsplit(a,2)
print(split)


# np.vsplit()
# it split along row wise
# example
print("v.split()")
a = np.array([[1,2,3,4],
              [5,6,7,8],
              [9,10,11,12]])
split= np.vsplit(a,3)
print(split)


# np.dsplit()
# split along third elements
# example
print("d.split()")
a = np.arange(16).reshape(2,2,4)
split=np.dsplit(a,2)
print(split)


# COPYING IN NUMPY
print("copying in numpy")
# assignment in copying
# in numpy when you assign one array to another , it doesn't create a new copy
# it's only create a view
print("assignment - view only")
a1= np.array([1,2,3])
a2=a1                # view
a2[0] = 22           # # changing the value
print(a1)
print(a2)

# shallow copy() - view
print("shallow copy()")
# a new array is created
# but the data do not copy - it's only a view
# so if you change the data it does not the real array it's only a view
# example
a1 = np.array([1,2,3])
a2 = a1.view()
a2[1]= 55
print(a1)
print(a2)


# depp copy()-copy
print("deep copy")
# it's a copy that create a complete new array
# changes in one array will does not change another
# example
a1 = np.array([1,2,3])
a2 = a1.copy()
a2[0] = 99
print(a1)               # original array it does not change
print(a2)               # copied array it will change or it creates a new array



