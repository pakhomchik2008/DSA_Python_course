class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def append(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length+=1
    def remove(self,index):
        if index == self.length-1 or self.length == 1:
            self.tail = popped_node
        if index == 0:
            self.head = self.head.next
            self.head = None
        prev_node = self.head
        for _ in range(index-1):
            prev_node = prev_node.next
        popped_node = prev_node.next
        prev_node.next = popped_node.next
        popped_node.next = None
        self.length-=1
        return popped_node
        
        
        
    def __str__(self):
        values = []
        temp = self.head
        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next
        return ' -> '.join(values)

new_l_l = LinkedList()
new_l_l.append(10)
new_l_l.append(20)
new_l_l.remove(5)
print(new_l_l)