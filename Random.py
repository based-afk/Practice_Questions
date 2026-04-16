array=[1,2,3,4,5,6,70,8,9,10]

# def reverse(array):
#     size=len(array)
#     temp=[0]*size
#     j=0
#     for i in reversed(array):
#         temp[j]=i
#         j+=1
#     return temp

# temp=reverse(array)
# print(temp)

# def reverse(array):
#     i=0
#     j=len(array)-1
    

#     while(i<j):
#         array[i],array[j]=array[j],array[i]
#         i+=1
#         j-=1
# reverse(array)

# print(array)

# def largest(array)->int:
#     largest=array[0]
#     for i in array:
#         if i > largest:
#             largest=i
#     return largest


def largest(arr,i):
    if i==len(arr)-1:
        return arr[i]
    large=largest(arr,i+1)
    return max(large,arr[i]) 

result=largest(array,0)
print(f"The largest element is: {result}")

    

    



