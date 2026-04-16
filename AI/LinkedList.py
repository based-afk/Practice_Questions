class node:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next
class linked_list:
    def __init__(self,head=None):
        self.head=head

    def insert(self,data):
        new_node=node(data)
        if self.head is None:
            self.head=new_node
            return
        current_node=self.head
        while current_node.next:
            current_node=current_node.next
        current_node.next=new_node
    def print_list(self):
        current_node=self.head
        while current_node:
            print(f"{current_node.data}-> ",end="")
            current_node=current_node.next
l1=linked_list()
for i in range(0,6):
    l1.insert(i)
l1.print_list()


