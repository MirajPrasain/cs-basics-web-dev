import numpy as np 

array1 = np.array([10,21,30,41,50])

array2 = np.array([2,3,2,3,2])  


result1 = array1 + 3  #adds 3 to each element of array 
print(result1)
print(np.add(array1, 3))  #same using functions


result2 = array1+ array2    #adds all elements of array1 and array2 
print(result2)
print(np.add(array1 , array2))  #same using functions


print(array1 % array2)  #modular division 
print(np.mod(array1, array2)) #using functions 

#for power, x ** y or .power(x,y)

#for reciprocal 1/x or .reciprocal(x)
print(np.reciprocal([3,1,5,2,1]))  


#adding 2d arrays 
darray1  = np.array([[1,2,3],[1,2,3]])
darray2 = np.array([[4,5,6],[4,5,6]])

print(np.add(darray1, darray2))


