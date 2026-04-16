import array as arr
values=arr.array('i',[5,6,1,65,23,554,28])
sorted_array=sorted(values)

def binarysearchhelper(array,target):
    start=0
    end=len(values)-1
    return binarysearch(array,target,start,end)


def binarysearch(array,target,start,end)->int:

    if start>end:
        return -1

    mid=start+(end-start)//2

    if target<array[mid]: 
        return binarysearch(array,target,start,(mid-1))
    elif target>array[mid]:
        return binarysearch(array,target,mid+1,end)
    else:
        return mid

target=65

result=binarysearchhelper(values,target)
if result==-1:
    print(f"Target {target} not found!!")
else:
    print(f"Target {target} is found at index {result}")

    # leftarr=arr[:middle]
    # rightarr=arr[middle:]