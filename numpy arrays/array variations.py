import numpy as np

#Array filled with 0s

zero_array  = np.zeros(8)  #1d
print(zero_array)

zero_array2 = np.zeros((2,3)) #2d, (r,c)
print(zero_array2)

#Array filled with 1s
one_array = np.ones(8)
print(one_array)

one_array2 = np.ones((2,3))
print(one_array2)

empty_array = np.empty(4)
print(empty_array)   #Empty array prints the elements stored in previous array 

range_array = np.arange(4)  #0 to 3 
print(range_array)

range_array2 = np.arange(3,10)  #3 to 9
print(range_array2)


diagonal_array = np.eye (3)  #3 rows, 3 columns
print(diagonal_array)

spacing_array = np.linspace(0,20, num = 5)  #5 numbers from 0 to 20 with equal intervals
print(spacing_array)

