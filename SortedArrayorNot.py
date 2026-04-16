mylist=[1,2,3,4,5,6,5]
def check(list)->bool:
    sorted_list=sorted(list)
    if sorted_list == list:
        return True
    else:
        return False
print(check(mylist))
#2nd Approach
def opcheck(list)->bool:
    ascending=True
    descending=False
    for i in range(0,len(list)-1):
        if list[i]>list[i+1]:
            ascending=False
        if list[i]<list[i+1]:
            descending=False
    return ascending or descending

print(opcheck(mylist))




