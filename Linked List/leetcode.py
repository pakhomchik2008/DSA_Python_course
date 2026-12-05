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

    def get(self,index):
        if index == -1:
            return self.tail
        if index<-1 or index >= self.length:
            return None
        current = self.head
        for _ in range(index):
            current = current.next
        return current


    def remove(self,index):
        previous_node = self.get(index-1)
        popped_node = previous_node.next
        if index<0 or index>self.length:
            return False
        else:
            previous_node.next = popped_node.next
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