import numpy as np 
array1 = np.array([1,3,5,3,2,2,1])
np.random.shuffle(array1)   #changes the array itself 
print(array1)

print(np.unique(array1))  #prints only the unique items in the array, without repition 
print(np.unique(array1, return_index = True, return_counts=True)) #prints the indexes where the items are repeated, and count as well
      

newsize = np.resize(array1, (2,3)) #reshapes into 2,3 dimensiions
print(newsize)


print(newsize.flatten(order = 'C')) #puts in order of rows
print(newsize.flatten(order = 'F')) #puts in order of columns




