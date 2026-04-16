def Peak(array) -> int:
        low=0
        high=len(array)-1
        while low<=high:
            mid=low+((high-low)//2)
            if mid>0 and array[mid]<array[mid-1]:
                high=mid-1
            elif mid<len(array)-1 and array[mid]<array[mid+1]:
                low=mid+1
            else:
                return mid
array=[8,2,3,15,24,53,45,123]
result=Peak(array)
print(result)
