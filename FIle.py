class Palindrome:
    def __init__(self):
        pass
    def checker(self,str):
        str=str.lower()
        # j=len(str)-1
        # i=0
        # while(i<j):
        #         if str[i]!=str[j]:
        #             print("Not a Palindrome!!")
        #         j=j-1
        #         i+=1
        size=len(str)
        if str==str[size-1::-1] :
            
            print("Palindrome Enjoy!")
        else: print("No Palindrome No Enjoy ")


pal1=Palindrome()
pal1.checker("racecar")
pal1.checker("RaceCAr")
