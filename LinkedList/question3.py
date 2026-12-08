# Insertion at the beginning.
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

head = Node(10)
n2 = Node(20)
n3 = Node(30)

head.next = n2
n2.next = n3

new_node = Node(5)
new_node.next = head
head = new_node

temp = head

while temp != None:
    print(temp.data,end=" -> ")
    temp = temp.next
print("None")    