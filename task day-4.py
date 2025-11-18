import numpy as np

# stack two arrays vertically and horizontally
print("Stack two arrays vertically and horizontally.")
a = np.array([1,2,3])
b = np.array([4,5,6])
c=np.vstack((a,b))
print(c)
d = np.hstack((a,b))
print(d)


# Split a 1D array into equal parts.
print("Split a 1D array into equal parts.")
a = np.array([1,2,3,4,5,6,7,8,9,10])
print(np.split(a,2))


# Demonstrate shallow vs deep copy.
print("Demonstrate shallow vs deep copy.")
print("deep copy")
a1 = np.array([1,2,3,4,5,6,7,8,9,10])
a2 = a1.copy()
a2[1]=99
print(a1)
print(a2)                            # deep copy

print("shallow copy")
a1 = np.array([1,2,3,4,5,6,7,8,9,10])
a2 = a1.view()
a2[0]=50
print(a1)
print(a2)                           # shallow copy


# Concatenate two arrays [1,2,3] and [4,5,6].
print("Concatenate two arrays [1,2,3] and [4,5,6].")
a1=np.array([1,2,3])
a2=np.array([4,5,6])
print(np.concatenate((a1,a2)))

# Stack two 3×3 identity matrices vertically.
print("Stack two 3×3 identity matrices vertically.")
i = np.eye(3, dtype=int)
stacking = np.vstack((i,i))
print(stacking)

# Split an array of size 20 into 4 equal chunks
print("Split an array of size 20 into 4 equal chunks")
a = np.arange(20)
split= np.split(a,4)
print(split)


# Show with code how modifying a .view() changes the original array but .copy() does not.
print("Show with code how modifying a .view() changes the original array but .copy() does not.")
print("view array")
a1= np.array([1,2,3,4])
a2=a1.view()
a2[0]=99
print("original array: ", a1)
print("view array: ", a2)

print("copy array")
a1 = np.array([1,2,3,4])
a2=a1.copy()
a2[0]=99
print("original array: ", a1)
print("copying array: ", a2)


# Create two arrays of shape (2×3) and horizontally stack them into a (2×6) array.
print("Create two arrays of shape (2×3) and horizontally stack them into a (2×6) array.")
a1= np.array([[1,2,3],
              [4,5,6]])
a2=np.array([[7,8,9],
             [10,11,12]])
stack=np.hstack((a1,a2))
print(stack)