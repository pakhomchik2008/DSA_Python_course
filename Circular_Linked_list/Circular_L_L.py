class Node:
    def __init__(self, value):
        self.value = value
        self.next = None



class CSLinkedList:     #creating a circular linked list with 1 node
    def __init__(self):
        new_node = Node(value)
        new_node.next = new_node #pointing to itself
        self.head = new_node
        self.tail = new_node
        self.length = 1

class CSLinkedList:     #creating a circular linked list with nothing
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
