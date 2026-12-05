# #Linked lists
# #Linked list is a form of a sequential collection and it does not have to be in order.A linked list is made up
# of independent nodes that may contain any type of data and each node has a reference to the next noder in the link

# head - first node
# tail - last node(has null)
# nodes - data and references


# Linked list vs Python list

# ptthon list - we have indexes -----> O(1) time complexity
#linked list - elements are not located not to each other, they are spread -----> have the pointers

# --------------------------------------------------------------------------------------------------------

# Types of Linked lists
# - Singly Linked List
# - Circular Singly Linked List
# - Doubly Linked List
# - circular Doubly Linked List

# -------------------------------------------------------------------------------------------------------

# Node Class
# Node - Value and Pointer to the next node
# Node class used to create invidiual nodes in the linked list it only cares about a data nd who is the neighbour

# class Node:
#     def __init__(self,value):
#         self.value = value
#         self.next = None
# new_node = Node(10)
# print(new_node)
# print(new_node.value)

# Time and Space Complexity --->O(1)

# ------------------------------------------------ Singly Linked List -----------------------------------------


# class Node:
#     def __init__(self,value):
#         self.value = value
#         self.next = None

# class LinkedList:
#     def __init__(self):
#         new_node = Node(value)
#         self.head = new_node
#         self.tail = new_node


# class LinkedList:
#     def __init__(self,value):
#         new_node = Node(value) ---------->O(1)
#         self.head = new_node -------------->O(1)
#         self.tail = new_node
#         self.length = 1 --------------> O(1)

# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#         self.length = 0

# new_linked_list = LinkedList(10)
# new_linked_list = LinkedList()

# print(new_linked_list)
# print(new_linked_list.head)
# print(new_linked_list.head.value)
# print(new_linked_list.length)


# Time and Space complexity


# -------------------------------------------------------------------- Inserion to linkedlist in memory --------------------------------------

# At the beginning of the linked list
# after a node in the middle of linked list
# at the end of a linked list

#insert a node to the end of a linked list

# create a new node(next pointer=none by def)
# update last nodes next pointer to a new node 
# update a tail to point to a new node


# class Node:
#     def __init__(self,value):
#         self.value = value
#         self.next = None

# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#         self.length = 0
#     def append(self,value): #------->O(1)
#         new_node = Node(value) #------->O(1)
#         if self.head == None: #------->O(1)
#             self.tail = new_node #------->O(1)
#             self.head = new_node
#         else:
#             self.tail.next = new_node #------->O(1)
#             self.tail = new_node #------->O(1)
#         self.length +=1 #------->O(1)

# new_linked_list = LinkedList()
# new_linked_list.append(10)
# new_linked_list.append(20)
# print(new_linked_list.length)

# Time Complexity ---> O(1)
# Space complexity ---> O(1)

# -------------------------------------------------------------------- Print Linked List --------------------------------------


# class Node:
#     def __init__(self,value):
#         self.value = value
#         self.next = None

# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#         self.length = 0
#     def append(self,value): #------->O(1)
#         new_node = Node(value) #------->O(1)
#         if self.head == None: #------->O(1)
#             self.tail = new_node #------->O(1)
#             self.head = new_node
#         else:
#             self.tail.next = new_node #------->O(1)
#             self.tail = new_node #------->O(1)
#         self.length +=1 #------->O(1)



#     def __str__(self):
#         pass
# new_linked_list = LinkedList()
# new_linked_list.append(10)
# new_linked_list.append(20)
# print(new_linked_list.length)


#------------------------------------------------------------------------------------

# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#         self.length = 0
#     def append(self,value): #------->O(1)
#         new_node = Node(value) #------->O(1)
#         if self.head == None: #------->O(1)
#             self.tail = new_node #------->O(1)
#             self.head = new_node
#         else:
#             self.tail.next = new_node #------->O(1)
#             self.tail = new_node #------->O(1)
#         self.length +=1 #------->O(1)



    # def __str__(self):
    #     temp_node = self.head
    #     result = ''
    #     while temp_node is not None:
    #         result +=str(temp_node.value)
    #         if temp_node.next is not None:
    #             result += '->'
    #         temp_node = temp_node.next
    #     return result

    
# new_linked_list = LinkedList()
# new_linked_list.append(10)
# new_linked_list.append(20)
# print(new_linked_list.length)

#------------------------------------------------------------------------------------


class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    def append(self,value): #------->O(1)
        new_node = Node(value) #------->O(1)
        if self.head == None: #------->O(1)
            self.tail = new_node #------->O(1)
            self.head = new_node
        else:
            self.tail.next = new_node #------->O(1)
            self.tail = new_node #------->O(1)
        self.length +=1 #------->O(1)
    
    def prepend(self,value):
        new_node = Node(value)

        
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length+=1
        return True

    def insert(self,index,value):
        new_node = Node(value)
        if index<0 or index > self.length:
            return False
        elif self.length == 0:
            self.head = new_node
            self.tail = new_node
        elif index == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            temp_node = self.head
            for _ in range(index-1):    # ------------->O(n)
                temp_node = temp_node.next

            new_node.next = temp_node.next
            temp_node.next = new_node
    
    def traverse(self):     # Time Complexity --> O(n).   # Space Complexity ---> O(1)
        current = self.head
        while current is not None:
            print(current.value)
            current = current.next

    def search(self,target):
        index = 0
        current = self.head
        while current is not None:
            if current.value == target:
                return index
            current = current.next
            index +=1
        return -1

    def get(self,index):
        if index == -1:
            return self.tail
        if index<-1 or index >= self.length:
            return None
        current = self.head
        for _ in range(index):
            current = current.next
        return current

    def set_value(self,index,value):
        temp = self.get(index)
        if temp is not None:
            temp.value = value
            return True
        return False

    def pop(self):          # remove and return 1 
        poped_node = self.head
        if self.length ==1:
            self.head,self.tail = None
        else:
            self.head = self.head.next
            poped_node.next = None
        self.length-=1
        return poped_node

    def pop_last(self):

        if self.length ==0:
            return None
        popped_node = self.tail
        if self.length==1:
            self.head,self.tail = None
        else:
            temp = self.head
            while temp.next is not self.tail:
                temp = temp.next

        self.tail=temp
        temp.next = None
        self.length-=1
        return popped_node

    def remove(self,index):
        if index>=self.length or index<0:
            return None
        if index == 0:
            return self.pop()
        if index == self.length-1:
            return self.pop()
        prev_node = self.get(index-1)
        popped_node = prev_node.next
        prev_node.next = popped_node.next
        popped_node.next = None
        self.length-=1
        return popped_node.value

    def delete_all(self):
        self.head = None
        self.tail = None
        self.length = 0
        


    def __str__(self):
            temp_node = self.head
            result = ''
            while temp_node is not None:
                result +=str(temp_node.value)
                if temp_node.next is not None:
                    result += '->'
                temp_node = temp_node.next
            return result
            

new_linked_list = LinkedList()
new_linked_list.append(10)
new_linked_list.append(20)
new_linked_list.prepend(40)
new_linked_list.insert(-5,50)
new_linked_list.traverse()
print(new_linked_list.set_value(2,50))
print(new_linked_list)


new_linked_list = LinkedList()
new_linked_list.prepend(10)
new_linked_list.append(50)
new_linked_list.prepend(150)

print(new_linked_list)
print(new_linked_list.pop())

print(new_linked_list.remove(1))


# time complexity ----> O(1)
# Space complexity ---->0(1)


