class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
    
    def __str__(self):
        return str(self.value)

class CSLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    
    def __str__(self):
        temp_node = self.head
        result = ''
        while temp_node is not None:
            result += str(temp_node.value)
            temp_node = temp_node.next
            if temp_node == self.head:  # Stop condition for circular list
                break
            result += ' -> '
        return result
    
    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
        else:
            self.tail.next = new_node
            new_node.next = self.head
            self.tail = new_node
        self.length += 1
    
    def delete_by_value(self, value):
        if self.length == 0:
            return None
        prev = self.head
        pointer = prev.next
        if prev.value == value:
            if self.length == 1:
                self.head = None
                self.tail = None
            else:
                self.head = prev.next
                self.tail.next = self.head
            prev.next = None
        elif pointer.value == value:
            prev.next = pointer.next
            if pointer == self.tail:
                self.tail = prev
            pointer.next = None
        else:
            while pointer.value != value:
                prev = pointer
                pointer = pointer.next
                if pointer == self.head:
                    return 'Value not in list'

            if pointer == self.tail:
                self.tail = prev
                self.tail.next = self.head
                pointer.next = None
            else:
                prev.next = pointer.next
                pointer.next = None

        self.length -= 1


cs = CSLinkedList()
cs.append(10)
cs.append(20)
cs.append(30)
cs.append(40)
cs.delete_by_value(40)
print(cs)