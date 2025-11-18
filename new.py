import numpy as np

a = np.array([[1,2,3],[4,5,6]])
b = np.array([[7,8,9],[10,11,12]])
print(a,b)
c = np.hstack((a,b))
print(c)


# [[1,2,3],
#  [4,5,6],
#  [7,8,9],
#  [10,11,12]]

arr = np.array([1,2,3])
arr_view=arr.view()
print(arr.view)


arr=np.random.randint(1,50,25).reshape(5,5)
print(arr)
arr[arr>25]=0
print(arr)

arr=np.arange(30).reshape(6,5)
print(arr)
arr2=arr[2]
print(arr2)