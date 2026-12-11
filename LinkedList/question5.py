# Write a complete Python program in VS Code:
# - Create a linked list: 10 → 20 → 30 → 40
# - Delete the first node.
# - Display the remaining linked list.
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

head = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

head.next = n2
n2.next = n3
n3.next = n4

head = head.next
temp = head
while temp != None:
    print(temp.data,end=" -> ")
    temp = temp.next
 