# Traversal...
# Creates a Node class.
# Creates four nodes: 10, 20, 30, 40.
# Connects all four nodes.
# Stores the first node in head.
# Uses a while loop to display all values.

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

n1.next = n2
n2.next = n3
n3.next = n4

head = n1
temp = head
while temp != None:
    print(temp.data)
    temp = temp.next
