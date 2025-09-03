list = [5,4,3,2,1]


for i in range(5):##4times  #i = 0, i = 1, i = 2
    for j in range(4): #j = 0, j = 1, j = 2 
        if list[j]>list[j+1]: #5>4 , 5>3, 5>2
            list[j],list[j+1] = list[j+1],list[j] #[4,5,3,2,1], [4,3,5,2,1], [4,3,]


print(list)




