
import numpy as np


print("slice arrays into sub array")
# slice 2d arrays into sub arrays
a = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])
sub_array = a[:2,:3]
print(sub_array)              # first 2 rows and first 3 columns

print("ow wise max and col wise min ")
# find row wise max and col wise min
a1=np.array([[1,2,3],
             [4,5,6],
             [6,7,8]])
print(a1.max(axis=1))         # row wise max
print(a1.min(axis=0))         # col wise min

# broadcasting
print("broadcasting")
a = np.array([[1,2,3],[4,5,6]])
print(a+10)
print(a*10)
print(a-10)

# slice first 5 elements from an array of numbers 1-20
print("first 5 elements in 1-20")

a = np.arange(1,21)
print("original array:",a)
print("sliced array:", (a[:5]))

# extract diagonal element of a 4*4 matrix
a = np.arange(1,17)
print("original matrix: ",a.reshape(4,4))
print("diagonal elements: ", np.diag(a.reshape(4,4)))


# replace all negative value with zeros
print("replace all - into 0")
array = np.arange(-10,10,3)
print("original array:", array)
array[array<0] = 0
print("replaced array: ", array)

# create 10*10 array with border =1, inside=0
array= np.ones((10,10),dtype=int)
array[1:-1, 1:-1]=0
print(array)

# create 5*5 random integer array(1-50) and replace values >25 with  99
arr=np.random.randint(1,51,size=(5,5))
print("original array: ", arr)
arr[arr>25]=99
print("replaced array: ",arr)

