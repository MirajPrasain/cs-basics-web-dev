list = [5,4,3,2,1]

j = 0

for i in range(5-j):##4times  #i = 0, i = 1, i = 2
    if list[i]>list[i+1]: #5>4 , 5>3, 5>2
        list[i],list[i+1] = list[i+1],list[i] #[4,5,3,2,1], [4,3,5,2,1], [4,3,]
        j = j + 1


print(list)



