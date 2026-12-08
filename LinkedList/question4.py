# Insertion at the end.

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

head = Node(101)
n2 = Node(102)
n3 = Node(103)

head.next = n2
n2.next = n3

new_node = Node(104)
temp = head

while temp.next != None:
    temp = temp.next
temp.next = new_node   

temp = head
while temp != None:
    print(temp.data,end=" -> ")
    temp = temp.next
print("None")    
