# #Brute Force Solution
from array import *
vals=array('i',[5,9,4,3,2,1,7,4,9]) #(9,4,7,1,2,3,4,9,5)->(3,2,1,7,4,9,5,9,4)
# def movekspaces(arr,k):
#     size=len(arr)
#     k=k%size
#     temp=array('i',[0]*k)
#     for i in range(0,k):
#         temp[i]=arr[i]
#     for i in range(k,size):
#         arr[i-k]=arr[i]
#     for i in range(size-k,size):
#         arr[i]=temp[i-(size-k)]
# movekspaces(vals,12)
# print(vals)

#Optimal Solution

def rotatearr(arr,k):
    size=len(arr)
    k=k%size
    arr.reverse()
    arr[0:size-k]=arr[0:size-k][::-1]
    arr[size-k:size]=arr[size-k:size][::-1]
rotatearr(vals,12)
print(vals)




