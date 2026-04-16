# class Search:
#     def __init__(self,list,usinp,target):
#         self.sort(list)
#         high=len(list)
#         if usinp==1:
#             self.Binary_Search(list,0,)
#         else:
#             self.Linear_Search()
            
#     def sort(self,list):
#         list.sort()



#     def Binary_Search(self,list,low,high,target):
#         mid=int((low+high)/2)
#         if low>high:
#             return
#         elif target<list[mid]:
#             return self.Binary_Search(list,low,mid-1,target)
#         elif target>list[mid]:
#             return self.Binary_Search(list,mid+1,high,target)
#         else:
#             return mid
#     def Linear_Search(self,list,target):
#         if target in list:
#             return list.index(target)
#         else:
#             return -1
# List=[10,24,21,55,78,93,24,67,87]

# usinp=int(input("Press 1 for Linear Search or 2 for Binary Search"))
# target=int(input("Enter the target element"))
# obj1=Search(List,usinp,target)
# print(result)
List=[1,23,45,12,67,82,92,74,56]
def partition(low,high,array):
    i=low
    j=high
    pivot=array[low]
    while i<j:
        while i<high and array[i]<=pivot :
            i=i+1
        while array[j]>pivot :
            j-=1
        if i<j :
            array[i],array[j]=array[j],array[i]
    array[low],array[j]=array[j],array[low]
    return j
def quicksort(low,high,List):
    if low<high:
        j=partition(low,high,List)
        quicksort(low,j-1,List)
        quicksort(j+1,high,List)
quicksort(0,len(List)-1,List)
print(List)


