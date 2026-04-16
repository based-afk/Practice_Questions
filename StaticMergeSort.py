class MergeSort:
    @staticmethod
    def mergesort(nums):
        if len(nums)<=1:
            return
        length=len(nums)
        middle=length//2
        leftnum=nums[:middle]
        rightnum=nums[middle:]
        MergeSort.mergesort(leftnum)
        MergeSort.mergesort(rightnum)
        MergeSort.merge(leftnum,rightnum,nums)
    @staticmethod
    def merge(leftnum,rightnum,nums):
        leftsize=len(leftnum)
        rightsize=len(rightnum)
        i,l,r=0,0,0
        while l<leftsize and r<rightsize:
            if leftnum[l]<rightnum[r]:
                nums[i]=leftnum[l]
                i,l=i+1,l+1
            else:
                nums[i]=rightnum[r]
                i,r=i+1,r+1
        while l<leftsize:
            nums[i]=leftnum[l]
            i,l=i+1,l+1
        while r<rightsize:
            nums[i]=rightnum[r]
            i,r=i+1,r+1
nums=[float('-inf'),20,14,-21,65,-97]
MergeSort.mergesort(nums)
print(nums)            
        
