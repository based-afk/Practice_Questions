class Solution:
    def __init__(self,search_type):
        self.search_type=search_type 
    def search(self,nums,target):
        if self.search_type==1:
            return self.__binary_search(nums,target,0,len(nums)-1)
        elif self.search_type==2:
            return self.__linear_search(nums,target,0,len(nums)-1)

    def __binary_search(self,nums,target,low,high):
        mid=low+((high-low)//2)
        if low>high:
            return -1
        if target<nums[mid]:
            return self.__binary_search(nums,target,low,mid-1)
        elif target>nums[mid]:
            return self.__binary_search(nums,target,mid+1,high)
        else: return mid
    def __linear_search(self,nums,target,low,high):
        mid=low+((high-low)//2)
        if low>high:
            return -1
        if low==high:
            return (low if target is nums[low] else -1)
        left_half=self.__linear_search(nums,target,low,mid)
        if left_half!=-1:
            return left_half
        right_half=self.__linear_search(nums,target,mid,high)
        return right_half
nums=[0,10,20,30,40,50,60]
objects={}
search=int(input("Enter 1 for Binary Search and 2 for Linear Search: "))
target=int(input("Enter the target number: "))

for i in range(2):
    object_name=f"object_{i+1}"
    objects[object_name]=Solution(search)
for obj in objects.values():
    result=obj.search(nums,target)
    print(f"Value found at index {result}" if result!=-1 else "Number not in array")


