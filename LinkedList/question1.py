# Create a Node class with a constructor.
# Create three nodes containing 10, 20, and 30.
# Connect the first node to the second.
# Connect the second node to the third.
# Print all three values using the connections.

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

n1.next = n2
n2.next = n3

print(n1.data)
print(n1.next.data)
print(n1.next.next.data)