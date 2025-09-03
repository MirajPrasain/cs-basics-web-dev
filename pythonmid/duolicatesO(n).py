def find_duplicate(nums): 
  l = len(nums) - 1
  asum = l//2 * (1 + l)
  dsum = sum(nums)
  duplicate = dsum - asum
  return duplicate
print(find_duplicate([3,2,2,1]))




    
    

#[1,3,4,3,2,]
#loop 1.1
#x = 1
#loop 1.2
#is 1 = 3,4,3,2? 

#loop 2.1
#x = 3
#is x = 4,3,2,1
