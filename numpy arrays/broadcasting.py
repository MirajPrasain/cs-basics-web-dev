import numpy as np

array1 = np.array([1,2,9,8,3])

array2 = np.array([[10,20,30,40,50], 
                   [60,70,80,90,100]])

print(np.add(array1,array2))


array3 = np.array([ [[5,6,7],
                     [6,7,9]],

                    [[8,2,5],
                     [1,2,4]] ]) 


print(array3[0,0,1])

print(array3[1,0,1])


array2 = np.array([ [3,9,0],
                     [2,7,5] ])

print(array2[0:])


