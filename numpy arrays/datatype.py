import numpy as np

examplearray = np.array([1,2,3,4,5])

print(examplearray.dtype)

examplearraytwo = np.array(["s","t","u", "v"])

print(examplearraytwo.dtype)

examplearray3 = np.array([1.2,3.5,5.5,7.8])

print(examplearray3.dtype)

examplearray4 = np.array([True, False])
print(examplearray4.dtype)

examplearray5 = np.array(["True", "False"])
print(examplearray5.dtype)

egarray6 = np.array([1,2,3,4,5], dtype = str)  #converting data types
print(egarray6)
print(egarray6.dtype)


egarray7 = np.array([1,2,3,4,5], dtype = "f")  #converting data type to float using short form
print(egarray7)
print(egarray7.dtype)

egarray = np.array([1,2,3,4,])

converted_array = np.float16(egarray)  #Converting arrays using functions 
print(converted_array.dtype)


