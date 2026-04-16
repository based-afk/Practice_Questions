list=[3,7,8,5,4,2,6,1]
def mergeSort(arr):
    length=len(arr)
    if length<=1: return
    middle=length//2

    i,j=0,0
    leftarr=(middle)*[0]
    rightarr=(length-middle)*[0]
    for i in range(0,length):
        if i<middle:
            leftarr[i]=arr[i]
        else:
            rightarr[j]=arr[i]
            j+=1
   
    mergeSort(leftarr)
    mergeSort(rightarr)
    merge(leftarr,rightarr,arr)
def merge(leftarr,rightarr,arr):
    leftsize=int(len(arr)/2)
    rightsize=int(len(arr)-leftsize)
    i,l,r=0,0,0
    while(l<leftsize and r<rightsize):
        if leftarr[l]>rightarr[r]:
            arr[i]=rightarr[r]
            i=i+1 
            r=r+1
        else:
            arr[i]=leftarr[l]
            i=i+1
            l=l+1
    while(l<leftsize):
        arr[i]=leftarr[l]
        i=i+1
        l=l+1
    while(r<rightsize):
        arr[i]=rightarr[r]
        i=i+1 
        r=r+1
mergeSort(list)
print(list)




