class MergeSort:
    def merge_sort(self,nums):
        if len(nums)<=1:
            return
        j=0
        length=len(nums)
        middle=length//2
        leftnum=nums[:middle]
        rightnum=nums[middle:]
        # for i in range(0,length):
        #     if i<middle:
        #         leftnum[i]=nums[i]
        #     else :
        #         rightnum[j]=nums[i]
        #         j+=1
        self.merge_sort(leftnum)
        self.merge_sort(rightnum)
        self.merge(leftnum,rightnum,nums)

    def merge(self,leftnum,rightnum,nums):
        leftsize=len(leftnum)
        rightsize=len(rightnum)
        l,r,i=0,0,0
        while l<leftsize and r<rightsize :
            if leftnum[l]>rightnum[r]:
                nums[i]=rightnum[r]
                i,r=i+1,r+1
            else:
                nums[i]=leftnum[l]
                i+=1
                l+=1
        while l<leftsize:
            nums[i]=leftnum[l]
            i,l=i+1,l+1
        while r<rightsize:
            nums[i]=rightnum[r]
            i,r=i+1,r+1

l1=MergeSort()
nums=[float('-inf'),float('inf'),12,-21,25,-52]
l1.merge_sort(nums)
print(nums)
        
        


