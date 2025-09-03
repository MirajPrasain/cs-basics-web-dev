def find_missing_number(nums): 
  l = len(nums)
  newarray = [ _ for _ in range(sorted(nums)[0],sorted(nums)[l-1]+1)]
  return sum(newarray) - sum(nums)
print(find_missing_number([2,5,4,1]))


