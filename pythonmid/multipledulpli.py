def multiple_duplicates(nums):
  newarray = [] 
  l = len(nums) - 2
  #print(l)
  asum = l//2 * (1 + l) +2
  #print(asum)
  dsum = sum(nums)
  
  #print(dsum)
  diff = dsum - asum
  #print(diff)
  for i in range(len(nums)):
    if nums[i] < diff: 
      newarray += nums[i]
      return(newarray)
    
   
      


print(multiple_duplicates([3,2,2,1,1]))



    