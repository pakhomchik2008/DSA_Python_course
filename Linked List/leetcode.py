import math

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

    def remove(self, index):
        if index < 0 or index >= self.length:
            return None
    
        # if node to be removed is the head node
        elif index == 0:
            popped_node = self.head
            if self.length == 1:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next
            popped_node.next = None
            self.length -= 1
            return popped_node
    
        else:
            temp = self.head
            for _ in range(index - 1):
                temp = temp.next
    
            popped_node = temp.next
            
            # if node to be removed is the tail node
            if popped_node.next is None:
                self.tail = temp
    
            temp.next = temp.next.next
            popped_node.next = None
            self.length -= 1
            return popped_node

    # def reverse(self):
    #     previous = None
    #     current = self.head
    #     for _ in range(self.length):
    #         next_node = current.next
    #         current.next = previous
    #         previous = current
    #         current = next_node

    #     self.head = self.tail
    #     self.head = previous

    def reverse(self):
        previous = None
        current = self.head
        for _ in range(self.length):
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        self.tail = self.head
        self.head = previous
    
    def find_middle(self):
        # current = self.head
        # for _ in range(self.length//2):
        #     current = current.next
        # return current

        # slow = self.head
        # fast = self.head

        # while slow is not None and fast.next is not None:
        #     slow = slow.next
        #     fast = fast.next.next
        # return slow

        def remove_duplicates(self):
            current = self.head
            check = set(self.head)
            while current.next is not None:
                if current.next.value not in check:
                    check.add(current.next.value)
                    current = current.next
                else:
                    current.next = current.next.next
                    self.length -=1
                
            


                    

                
            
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