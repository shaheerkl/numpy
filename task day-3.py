import numpy as np


# crate 1d array into 2d(3,4)
print("1d array into 2d")
arr = np.array([1,2,3,4,5,6,7,8,9])
print(arr.reshape(3,3))

# flatten a matrix into 1d
print("flatten matrix into 1d")
a2=np.array([[1,2,3],
             [4,5,6],
             [7,8,9]])
print(a2.flatten())

# transpose a 2d array
print("transpose a 2d array")
a = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])
print(a.T)

# create an array of numbers 1-12 and reshape into 3*4 matrix
print("Create an array of numbers 1–12 and reshape it into a 3×4 matrix.")
a = np.arange(1,13)
print(a.reshape(3,4))

# flatten a matrix into a 3*2 matrix
print("transpose 2*3 matrix into3*2")
a1 = np.array([[1,2,3],
               [4,5,6]])
print(a1.T)

# Reshape numbers 0–29 into a 6×5 matrix and extract the 3rd column.
print("Reshape numbers 0–29 into a 6×5 matrix and extract the 3rd column.")
a = np.arange(0,30).reshape(6,5)
print(a)
# extracting 3rd column

third_col = a[:,2]
print("extracting the 3rd column: ", third_col)

# Flatten a 3×3 matrix and sort elements in descending order.
print("Flatten a 3×3 matrix and sort elements in descending order.")
a = np.arange(1,10).reshape(3,3)
print(a)
flatten=a.flatten()
b=np.sort(flatten)[::-1]
print("descending order: ",b)

#
# Create an 8×8 checkerboard pattern using only zeros() and slicing.
print("Create an 8×8 checkerboard pattern using only zeros() and slicing.")
chek_bord=np.zeros((8,8),dtype=int)
chek_bord[::2, 1::2]=1
chek_bord[1::2, ::2]=1
print(chek_bord)
