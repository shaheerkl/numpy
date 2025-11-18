

import numpy as np

#1d array() and arang()

a = np.array([1,2,3])
print(a)
a = np.arange(10)
print(a)

#2d arrays() and arange()

a = np.array([[1,2,3], [4,5,6]])
print(a)
a = np.arange(1, 10, 2)
print(a)

# check array shape , size, dtype
b= np.array([[1,2,3], [4,5,6]])
print(b.shape)

b= np.array([[1,2,3], [4,5,6]])
print(b.size)

b=np.array([[1,2,3], [4,5,6]])
print(b.dtype)

# create a numpy array of 1 to 10
a = np.array([1,2,3,4,5,6,7,8,9,10])
print(a)

# generate a array of even numbers between 20 and 40
a = np.arange(20,41,2)
print(a)

# create an array of 20 random integers (1-50) and extract only the odd numbers
a= np.random.randint(1,51, 20)
print("random numbers: ", a)
odd_number=a[a % 2 !=0]
print(odd_number)

# Reshape a NumPy array of numbers 1–36 into a 6×6 matrix.
b = np.arange(1,37)
print(b.reshape(6,6))

