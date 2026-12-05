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

    def delete(self,index):
        popped = self.head
        for _ in range(index):
            popped = popped.next
        popped.next = None
        return popped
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
new_l_l.delete(1)
print(new_l_l)