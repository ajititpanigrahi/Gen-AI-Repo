# numpy
# *****
#     numpy stands for "numerical python"
#     fast "arrays operations"
#     matrix "calculations" , 2d array, 3d array
#     Linear Algebra
#     Machine Learning "Preprocessing"
#     "Better" Memory Utilization
#
#     > pip install numpy (pip is the tool which is used to download the numpy)
# numpy is class np is the alias
import numpy as np

# arr = np.array([10,20,30,40,50])
# new_arr = np.insert(arr,2,25)
# print(new_arr)

# arr1 = np.array([1,2,3,4,5])
# print(np.sum(arr1))
# print(np.mean(arr1))
# print(np.max(arr1))
# print(np.min(arr1))
# print(np.std(arr1))

# arr1 = np.array([[1],
#                  [2],
#                  [3]])
# arr2 = np.array([10,20,30])
# print(arr1 + arr2)


# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print(arr+10)

# arr = np.array([1,2,3,4,5])
# print(arr + 10)
# print(arr * 2)
# print(arr ** 2)

# arr1 = np.array([1,2,3])
# arr2 = arr1.copy()
# arr2[0] = 100
# print(arr1)     #[1 2 3]


# arr1 = np.array([1,2,3])
# arr2 = arr1
# arr2[0] = 100
# print(arr1)     #[100   2   3]


# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print(arr[0][0])
# print(arr[1][2])
# print(arr[:,1])
# print(arr[:,0])
# print(arr[:,2])     

# arr = np.array([10,20,30,40,50])
# print(arr[0], arr[-5])
# print(arr[4], arr[-1])
# print(arr[1:4])


# arr = np.arange(1,10)
# print(arr.reshape(3,3))

# arr = np.array([10,20,30,40,50])
# print(arr[0],arr[-5]) #10 10
# print(arr[2],arr[-3]) #30 30
# print(arr[0]) #10
# print(arr[-1]) #50
# print(arr[1:4]) #[20 30 40] , 1 index will be included , 4 index will be excluded

#arr.reshape(2,3,4) , 2 represents depth , 3 represents rows, 4 represents columns
# arr = np.arange(1,25)
# print(arr.reshape(2,3,4)) # reshape 1d array to 3d array
#out put
# [[[ 1  2  3  4]
#   [ 5  6  7  8]
#   [ 9 10 11 12]]
#
#  [[13 14 15 16]
#   [17 18 19 20]
#   [21 22 23 24]]]

#create an array 1 will be included , 10 will be excluded
# arr = np.arange(1,10)
# print(arr) #[1 2 3 4 5 6 7 8 9] 1d array
# print(arr.reshape(3,3)) #it is used to convert 1d to 2d array

#ceate a array , start with 1 stop at 10 , increase with 2
# arr = np.arange(1,10,2)
# print(arr)
# print(arr.shape)


# arr = np.eye(3)
# print(arr) #creating diagonal all ones

# arr = np.ones((3,3))
# print(arr) # creating ones 3x3 matrix

# arr = np.zeros((3,3))
# print(arr) # creating zeros 3X3 matrix


# arr = np.array([[1,2,3],
#                 [4,5,6],
#                 [7,8,9]])
# print(arr)
# print(arr.shape) #(3,3) shape is the property which will tell how many rows and columns

# arr = np.array([1,2,3,4,5])
# print(arr)
# print(type(arr))