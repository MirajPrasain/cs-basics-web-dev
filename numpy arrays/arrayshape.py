import numpy as np
array1 = np.array([[1,2,3,4,5],[1,2,3,4,5]])

print(array1.ndim) #ndim = number of dimensions
print(array1.shape)   #(2,5) = 2 rows, 5 columns 

array2 = np.array([1,2,3], ndmin = 5)

print(array2)    
print(array2.ndim)
print(array2.shape) 

#reshaping arrays 

array3 = np.array([1,2,3,4,5,6])


newarray3 = array3.reshape(2,3)    #array 3 must have enough elements to be reshaped   

print(array3)   
print(array3.shape)   #1 x 6 1d array, will be printed as (6,) not (1,6)
print(newarray3) #2 X 3  2d array 

