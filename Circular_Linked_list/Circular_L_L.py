class Node:
    def __init__(self, value):
        self.value = value
        self.next = None



# class CSLinkedList:     #creating a circular linked list with 1 node
#     def __init__(self,value):
#         new_node = Node(value)
#         new_node.next = new_node #pointing to itself
#         self.head = new_node
#         self.tail = new_node
#         self.length = 1

class CSLinkedList_None:     #creating a circular linked list with nothing
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    def append(self,value):
        new_node = Node(value)

# CSLinkedList = CSLinkedList(10)

# print(CSLinkedList.head.value)  # Output: 10

CSLinkedList_None = CSLinkedList_None()
print(CSLinkedList_None.head)  # Output: None

# Time Complexity: O(1) for both classes since we are just initializing the linked list with a single node or with nothing.
# Space Complexity: O(1) for both classes since we are only storing a single node or no nodes at all.


# ------------------------------------- Append Method -------------------------------------

# append - adding a new node to the end of the circular linked list

