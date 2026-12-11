# Write a complete Python program in VS Code:
# 1. Create a linked list: 5 → 15 → 25 → 35 → 45
# 2. Delete the last node.
# 3. Display the remaining linked list.

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

head = Node(5)
n2 = Node(15)
n3 = Node(25)
n4 = Node(35)
n5 = Node(45)

head.next = n2
n2.next = n3
n3.next = n4
n4.next = n5

temp = head
while temp.next.next != None:
    temp = temp.next
temp.next = None

temp = head
while temp != None:
    print(temp.data,end=" -> ")
    temp = temp.next
print("None")    