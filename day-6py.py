import numpy as np

# pending topics

# 1- np.linspace()
print("np.linspace()")
# it's used to created for evenly spaced values over a specific interval
# syntax(start,stop,num)
# example
a = np.linspace(1,20, 5)     # means 1-20 numbers that spaces are equal
print(a)                                     # start= start value,stop= stop value,num=how many num it will be


# 2- np.logspace()
print(" np.logspace()")
# used to create numbers spaced logarithmically between two powers of 10
# syntax(start,stop,num)
# example
a = np.logspace(1,4,4)
print(a)                                    # create value from 10*10 to 10*10*10*10


# 3- np.full()
print("np.full()")
# used to create an array that filled with constant value
# syntax(shape,fill value)
# example
a = np.full((3,3),7)
print(a)                                # 3,3 array that filled with full 7


# 4-np.take()
print("np.take()")
# used to select elements from an array using index position
# syntax(array,indices)
# example
a = np.array([10,20,30,40,50])
b=np.take(a,[0,2,4])
print("original array: ", a,)
print("taken  array: ", b)


# 5-np.nditer()
print("used to iterates over each element in array")
a = np.nditer([10,20,30,40,50])
for x in np.nditer(a):
    print(x)


# 6-np.repeat()
print("np.repeat()")
# used to repeat an element of an array
# syntax(array,how many times repeat)
# example
a = np.array([1,2,3,4,5,6])
b=np.repeat(a,2)
print("original array: ", a)
print("repeated array: ",b)


# 7-np.tile()
print("np.tile()")
# used to repeats the entire array a number of time
# syntax(array,repeat)
# example
a = np.array([1,2,3])
b = np.tile(a,3)
print("original array: ", a)
print("tile array: ",b)


# 8- astype()
print("np.astype()")
# used for converts array elements to a different data type
# syntax: array.astype(dtype)
# example
a = np.array([1.2,3.4,5.6])
b = a.astype(int)
print("original array: ", a)
print("astype array: ", b)


# 9-np.diag()
print("np.diag()")
# used for extract diagonal elements or create diagonal matrix
# example
a = np.array([[1,2,3],[4,5,6]])                     # extracting the elements
print(np.diag(a))

a = np.diag([5,6,7])                                # creating an array that digonal numbers are 567
print(a)


# 10-np.unique()
print("np.unique()")
# used to find unique elements in a array
# example
a = np.array([1,2,2,3,3,4,5,5])
print(np.unique(a))


# 11- np.dot()
print("np.dot()")
# used for performs matrix multiplication
# example
a = np.array([[1,2,],[3,4]])
b = np.array([[5,6],[7,8]])
print(np.dot(a,b))


a=np.array([1,2,3,4])
b=np.array([5,6,7,8])
print(np.vstack((a,b)))
print(np.hstack((a,b)))


a=np.arange(1,21).reshape(5,4)              # 5 rows and 4 column
print(a)

a = np.array([23,45,6,1,5,7,10])
b=(a>5)
print(b)

a =np.arange(1,21).reshape(5,4)
print(a,)
print(a.T)

a = np.random.randint(1,20,20)
print(a)
b = a[a>10]
print(b)

a= np.array([1,2,3,4,])
b= np.array([5,6,7,8])
print(a,b)
print(np.subtract(a,b))




a = np.array([10,20,30,40,50])
print(np.mean(a))
print(np.std(a))
print(np.median(a))
print(np.sum(a))

a = np.array([[1,2,3],[4,5,6]])
print(a[0])
print(a[1])