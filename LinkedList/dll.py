# Forward Traversing.

class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

head = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

head.next = n2
n2.prev = head

n2.next = n3
n3.prev = n2

n3.next = n4
n4.prev = n3

temp = head
while temp != None:
    print(temp.data,end=" <-> ")
    temp = temp.next
print("None")    