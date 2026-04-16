myList=[1,1,1,2,2,2,3,3,3,3]
size=len(myList)
count=1
j=0
for i in range(0,size):
    if myList[j]!=myList[i]:
        myList[j+1]=myList[i]
        j=j+1
        count+=1
for i in myList[0:count]:
    print(i,end=' ')