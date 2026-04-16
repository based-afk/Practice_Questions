List=[-2,3,-1,4,-1,-2]
max_sum=0
List.sort()
print(List)
for i in List:
    if i>=0:
        max_sum+=i
print(max_sum)