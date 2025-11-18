import numpy as np
from numpy import dtype
from unicodedata import normalize

# Generate random integers (1–100).
print("Generate random integers (1–100).")
a = np.random.randint(1,100)
print(a)

# Compute sum, mean, standard deviation.
print("Compute sum, mean, standard deviation.")
a = np.random.randint(1,100,20)
print(a)
print("sum: ", np.sum(a))
print("mean: ", np.mean(a))
print("standard deviation: ", np.std(a))

# Create an identity matrix with eye().
print("Create an identity matrix with eye().")
i = np.eye(5, dtype=int)
print(i)

# Generate 5 random integers between 1 and 20.
print("Generate 5 random integers between 1 and 20.")
a = np.random.randint(1,20,5)
print(a)

# Create a 5×5 random integer matrix and find its mean and standard deviation.
print("Create a 5×5 random integer matrix and find its mean and standard deviation.")
a = np.random.randint(1,50, size=(5,5))
print("random matrix: ", a)
print("mean: ", np.mean(a))
print("standard deviation: ", np.std(a))

# Find the most frequent number in a random array of 100 integers (0–10).
print("Find the most frequent number in a random array of 100 integers (0–10")
a = np.random.randint(1,11,100)
print(a)
freq_num =a[np.argmax(a)]
print("most frequent num: ", freq_num)
print("frequency: ", a.max())

# Normalize a 4×4 random integer array (scale values between 0 and 1).
print("Normalize a 4×4 random integer array (scale values between 0 and 1).")

a = np.random.randint(1,101, size=(4,4))        # normalized=x-min/ max-min
print("4/4 array: ", a)
normalized= (a - a.min()) / (a.max() - a.min())
print("normalized array:\n ", normalized)               # \n is used for getting result in next line



# Create two random 3×3 matrices and perform matrix multiplication.
print("Create two random 3×3 matrices and perform matrix multiplication.")
a= np.random.randint(1,101, size=(3,3))
b = np.random.randint(1,101, size=(3,3))
print("matrix1:\n", a, "\nmatrix2:\n",b)
c = np.dot(a,b)
print("multiplication matrix: \n", c)

# in matrix multiplication only use np.dot(), or @ symbol @is a shortcut method


