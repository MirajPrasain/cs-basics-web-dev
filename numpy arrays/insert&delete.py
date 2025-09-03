import numpy as np 

array = [1,3,6,3,53,21]

newarray = np.insert(array, 4, 40) #4th place
print(newarray) 

newarray2 = np.insert(array, [4,5], (99,9.5)) #4th and 5th place , removes decimal from float
print(newarray2) 




#adding new rows/ columns = requires axis 
#Adding a new row, axis = 0 
#np.insert(arrayname, index of row/column, value, axis = 0/1)

array2 = [ [1,2,3], [1,2,3]]
newarray3 = np.insert(array2, 2,69, axis = 0)   #after 2nd row(axis = 0)
print(newarray3)

newarray4 = np.insert(array2,2, 69, axis =1  ) #after 2nd column(axis = 1)
print(newarray4)


#Deleting 
#np.delete(array, index)  index of item to be deleted

newarray5 = np.delete(array, 3)
print(newarray5)
