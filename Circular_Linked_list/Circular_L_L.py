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

class CSLinkedList:     #creating a circular linked list with nothing
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0


    def append(self,value):
        new_node = Node(value)
        if self.length == 0:   #--------> O(1)
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
        else:       # --------> O(1)
            self.tail.next = new_node
            new_node.next=self.head
            self.tail = new_node
        self.length+=1

    def prepend(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head,self.tail = new_node
            new_node.next = new_node
        
        else:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = new_node

    def insert(self,index,value):
        new_node = Node(value)
        previous = self.head
        if index>self.length or index<0:
            raise Exception('index out of range')
        if index == 0:  # index = 0, nothing in the LL 
            if self.length == 0:
                self.head = new_node
                self.tail = new_node
                self.tail.next = new_node
            else: #if ll IS NOT EMPTY
                new_node.next = self.head
                self.head = new_node
                self.tail.next = self.head 
        elif index == self.length: # if we insert the node which is the last element
            self.tail.next = new_node
            new_node.next = self.head
            self.tail = new_node      
        else:       # if we inseret somewhere in the middle and list is not empty 
            for _ in range(index-1):
                previous = previous.next
            new_node.next = previous.next
            previous.next = new_node
        
        self.length+=1
        
    def traverse(self):
        pointer = self.head
        while pointer is not None:
            print(pointer.value,end=' -> ')
            pointer = pointer.next
            if pointer == self.head:
                print('None')
                break
    def search(self,value):
        pointer = self.head
        for i in range(self.length):
            if pointer.value == value:
                print(f'Found at index:', i ,'. Therefore -', end= ' ')
                return True
            pointer = pointer.next
        return False

    def get(self, index):
        if index == -1:
            return self.tail
        if index < 0 or index >= self.length:
            return None

        pointer = self.head
        for _ in range(index):
            pointer = pointer.next
        return pointer

    def set(self, index, value):
        pointer = self.get(index)
        if pointer is None:
            return False

        pointer.value = value
        return True

    def pop_first(self):
        pointer = self.head
        if self.length == 0:
            return None
        
        if self.length == 1:
            self.head = None
            self.tail = None
            return pointer
        else:
            self.head = self.head.next
            self.tail = self.head
            pointer.next = None
        self.tail.next = self.head
        self.length-=1
        return pointer.value
        

    def pop_last(self):
        if self.length == 1:
            self.head = None
            self.tail = None
            return pointer
        if self.length == 0:
            return None
        else:
            pointer = self.tail
            temp = self.head
            while temp.next is not self.tail:
                temp = temp.next
            self.tail = temp
            self.tail.next = self.head
            pointer.next = None
        self.length-=1
        return pointer

    def remove(self,index):
        if index < 0 or index >=self.length:
            return None

        elif index == 0:
            return self.pop_first()
        elif index == self.length:
            return self.pop_last
        
        prev = self.get(index-1)
        pointer = prev.next
        prev.next = prev.next.next
        pointer.next = None
        self.length-=1
        return pointer

    def delete_all(self):
        self.tail.next = None
        self.head = None
        self.tail = None
        self.length == 0

    def __str__(self):
        temp_node = self.head
        result = ''
        while temp_node is not None:
            result+=str(temp_node.value)
            temp_node = temp_node.next
            if temp_node == self.head:
                break
            result += ' -> '
        return result


# CSLinkedList = CSLinkedList(10)

# print(CSLinkedList.head.value)  # Output: 10

csLinkedList = CSLinkedList()
csLinkedList.append(10)
print("After append:", csLinkedList.head.value)    # expected 10

csLinkedList.prepend(50)
print("After prepend:", csLinkedList.head.value)   # expected 50

csLinkedList.append(100)
print("After append:", csLinkedList.head.value)    # expected 50

csLinkedList.insert(0, 2)
print("After insert:", csLinkedList.head.value)    # expected 2

csLinkedList.traverse()  # expected: 2, 50, 10, 100 on separate lines

# print(csLinkedList.search(120))
# print(csLinkedList.get(2))

csLinkedList.set(0,1001)
print(csLinkedList)
print(csLinkedList.remove(0))
print(csLinkedList)

csLinkedList.delete_all()
print(csLinkedList)
csLinkedList.append(10)
print(csLinkedList)
# Time Complexity: O(1) for both classes since we are just initializing the linked list with a single node or with nothing.
# Space Complexity: O(1) for both classes since we are only storing a single node or no nodes at all.


# ------------------------------------- Append Method -------------------------------------

# append - adding a new node to the end of the circular linked list

