# # Quick sort involves putting the pivot element in the right position
# class QuickSort:
#     def partition(self,nums,low,high):
#         pivot=nums[low]
#         i,j=low+1,len(nums)-1
#         while i<j:
#             while pivot>=nums[i]:
#                 i+=1
#             while pivot<=nums[j]:
#                 j-=1
#             if i<=j:
#                 nums[i],nums[j]=nums[j],nums[i]
#         nums[low],nums[j]=nums[j],nums[low]
#         return j
#     def quick_sort(self,nums,low,high):
#         if low<high:
#             temp=self.partition(nums,low,high)
#             self.quick_sort(nums,low,temp-1)
#             self.quick_sort(nums,temp+1,high)

# nums=[0,2,34,21,-23,float('-inf')]
# l1=QuickSort()
# l1.quick_sort(nums,0,len(nums)-1)
# print(nums)
class QuickSort:
    @staticmethod
    def partition(nums,low,high):
        pivot=nums[low]
        i,j=low+1,len(nums)-1
        while i<j:
            while nums[i]<=pivot:
                i+=1
            while nums[j]>=pivot:
                j-=1
            if i<j:
                nums[i],nums[j]=nums[j],nums[i]
        nums[low],nums[j]=nums[j],nums[low]
        return j
    @staticmethod
    def quicksort(nums,low,high):
        if low<high:
            temp=QuickSort.partition(nums,low,high)
            QuickSort.quicksort(nums,low,temp-1)
            QuickSort.quicksort(nums,temp+1,high)
nums=[0,2,34,21,-23,float('-inf')]
QuickSort.quicksort(nums,0,len(nums)-1)
print(nums)

    

