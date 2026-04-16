class Node:
    def __init__(self,value):
        self.value=value
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
    def insert(self,value):
        if self.head is None:
            head=Node(value)
        else:
            last = self.head
            while last :
                last=last.next
            last.next=Node(value)
    def print_list(self):
        last=self.head
        while last.next:
            last=last.next
            print(f"{last.value} -> ")