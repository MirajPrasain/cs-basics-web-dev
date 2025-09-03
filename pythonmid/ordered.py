def find_missing_number(nums): 
  l = len(nums)
  newarray = [ _ for _ in range(nums[0],nums[l-1]+1)]
  print(newarray)
  for i in range(len(newarray)) : 
    if not(nums[i] == newarray[i]):
      missing_number = newarray[i]
      return missing_number
print(find_missing_number([3,1,0]))

  #loop through array and take on element 
  #compare this element with a new list of element which is complete
  #if it doesnt exist in the nums array, return the number

# array = [ _ for _ in range(0,3)] 
# print(array)

#o to 5 (n) [0,1,2,3,5] n = 5
#returns 4 
#[3,4,5,6,7,9] 
#[3,4,5,6,7,8,9]


