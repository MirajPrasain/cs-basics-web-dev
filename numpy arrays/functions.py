import numpy as np 
array1 = np.array([1,2,3,43,34,])



#Searches array for a value, and then returns its index 
thisitem = np.where(array1 == 34)  #array1 refers to each element in the array1
print(thisitem)


array2 = np.array([4,5,5,4,5,6,7,8])
thisitem = np.where(array2 == 5)
print(thisitem)

#binarysearching & insert 

array3 = np.array([1,2,3,4,6,7,8])
insert_index = np.searchsorted(array3, 5)   #searches through array3 for the index where 5 can be inserted & returns it
print(insert_index)
print(array3)  #doesnt actually insert the element 

print(np.searchsorted(array3,[9,10,11], side = "right"))  #start searching from right instead of left/default


#Sorting numpy arrays 
array4 = np.array([53,62,5,2,41,54])
print(np.sort(array4))

print(np.sort(np.array(['a','s','d','f'])))  #can sort strings 

array5 = np.array([[1,3,5,7], [2,7,7,9]]) 
print(np.sort(array5))


array6 = np.array(['a' ,'b', 'c' ,'d' ,'e' ,'f' ,'g'])

return_vowels = array6[[True, False, False, False, True, False, False]] #double bracket 

print(return_vowels)

