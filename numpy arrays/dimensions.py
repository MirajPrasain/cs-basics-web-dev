import numpy as np 



dimensional_array = np.array([[2,3,5,3,2]])
print(dimensional_array.ndim)


array_one = np.array([[1,3,5,7], [2,7,7,9]])  #both should have same number of elements i.e 4

print(array_one)
print(array_one.ndim) #ndim prints number of dimensions

#Shortcut for N dimensions instead of giving 10 brackets

array_two = np.array([1,3,5,7],ndmin = 10)   #nd min gives minimum number of dimensions

print(array_two)
print(array_two.ndim)
