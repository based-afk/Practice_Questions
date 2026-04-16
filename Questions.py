# class MergeSort:
#     def mergesort(self,nums):
#         middle=len(nums)//2
#         if len(nums)<=1:
#             return
#         leftnum=nums[:middle]
#         rightnum=nums[middle:]
#         self.mergesort(leftnum)
#         self.mergesort(rightnum)
#         self.merge(leftnum,rightnum,nums)
#     def merge(self,leftnum,rightnum,nums):
#         leftlen=len(leftnum)
#         rightlen=len(rightnum)
#         i,l,r=0,0,0
#         while l<leftlen and r<rightlen:
#             if leftnum[l]<rightnum[r]:
#                 nums[i]=leftnum[l]
#                 i,l=i+1,l+1
#             else:
#                 nums[i]=rightnum[r]
#                 i,r=i+1,r+1
#         while l<leftlen :
#             nums[i]=leftnum[l]
#             i,l=i+1,l+1
#         while r<rightlen :
#             nums[i]=rightnum[r]
#             i,r=i+1,r+1
# l1=MergeSort()
# nums=[float('-inf'),-21,-32,-45,-12,-1,0,-67,-1233,-109]
# l1.mergesort(nums)
# print(nums)
# class Item:
#     def __init__(self,weight,value):
#         self.value=value
#         self.weight=weight
# def knapsack(capacity,items):
#     items.sort(key=lambda x: x.value/x.weight,reverse=True)
#     max_value=0.0
#     for item in items:
#         if capacity>item.weight:
#             capacity-=item.weight
#             max_value+=item.value
#         else:
#             max_value+=item.value*(capacity/item.value)
#             break
#     return max_value
# items=[Item(10,60),Item(20,100),Item(30,120)]
# capacity=50
# print(knapsack(50,items))
A = "AGGTAB"
B = "GXTXAYB"
dp=[]
for row in range(len(A)+1):
    row=[]
    for j in range(len(B)+1):
        row.append(0)
    dp.append(row)
for i in range(len(A)-1,-1,-1):
    for j in range(len(B)-1,-1,-1):
        if A[i]==B[j]:
            dp[i][j]=1+dp[i+1][j+1]
        else:
            dp[i][j]=max(dp[i+1][j],dp[i][j+1])
i,j=0,0
lcs=[]
while i<len(A) and j<len(B):
    if A[i]==B[j]:
        lcs.append(A[i])
        i,j=i+1,j+1
    elif dp[i+1][j]>=dp[i][j+1]:
        i+=1
    else:
        j+=1
print("".join(lcs))

    