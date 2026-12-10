# class Node:
#     def __init__(self, value):
#         self.value = value
#         self.next = None
    
#     def __str__(self):
#         return str(self.value)

# class CSLinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#         self.length = 0
    
#     def __str__(self):
#         temp_node = self.head
#         result = ''
#         while temp_node is not None:
#             result += str(temp_node.value)
#             temp_node = temp_node.next
#             if temp_node == self.head:  # Stop condition for circular list
#                 break
#             result += ' -> '
#         return result
    
#     def append(self, value):
#         new_node = Node(value)
#         if self.length == 0:
#             self.head = new_node
#             self.tail = new_node
#             new_node.next = new_node
#         else:
#             self.tail.next = new_node
#             new_node.next = self.head
#             self.tail = new_node
#         self.length += 1
    
#     def delete_by_value(self, value):
#         # ADDED: guard for empty list
#         if self.length == 0:
#             return None
#         prev = self.head
#         pointer = prev.next
#         if prev.value == value:
#             # ADDED: single node list -> head and tail become None
#             if self.length == 1:
#                 self.head = None
#                 self.tail = None
#             else:
#                 self.head = prev.next
#                 # ADDED: tail must point to new head, else circle breaks
#                 self.tail.next = self.head
#             prev.next = None
#         elif pointer.value == value:
#             prev.next = pointer.next
#             # ADDED: 2nd node is tail -> move tail back to prev
#             if pointer == self.tail:
#                 self.tail = prev
#             pointer.next = None
#         else:
#             # FIXED: was `while pointer.value:` (never compared with value)
#             while pointer.value != value:
#                 prev = pointer
#                 pointer = pointer.next
#                 # ADDED: wrapped around full circle -> value not found, stop infinite loop
#                 if pointer == self.head:
#                     return 'Value not in list'

#             if pointer == self.tail:
#                 # FIXED: was `prev = self.tail`, must move tail back
#                 self.tail = prev
#                 self.tail.next = self.head
#                 # FIXED: was `prev.next = None` (broke circle), cut the removed node
#                 pointer.next = None
#             else:
#                 prev.next = pointer.next
#                 pointer.next = None

#         # FIXED: moved out of `else`, so length decreases in every delete branch
#         self.length -= 1


# cs = CSLinkedList()
# cs.append(10)
# cs.append(20)
# cs.append(30)
# cs.append(40)
# cs.delete_by_value(40)
# print(cs)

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
 
    # def count_numbers(self):
    #     pointer = self.head
    #     seen = {}
    #     for i in range(self.length):
    #         seen[pointer.value] = seen.get(pointer.value,0) + 1
    #         pointer = pointer.next
    #     return seen

#     def count_nodes(self):
#         pointer = self.head
#         counter = 0
#         for _ in range(self.length):
#             counter+=1
#             pointer = pointer.next
#         return counter

# cs = CSLinkedList()
# cs.append(10)
# cs.append(10)
# cs.append(10)
# cs.append(30)
# print(cs.count_nodes())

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

    def split_list(self):
        first_list = CSLinkedList()
        second_list = CSLinkedList()
        
        mid = (self.length+1)//2
        count = 1
        curr = self.head

        first_list.head = self.head
        while count<=mid:
            first_list.append(curr.value)
            curr = curr.next
            count+=1 
        first_list.tail = curr
        first_list.tail.next = self.head


        head2 = curr
        second_list.head = curr
        while curr!=self.head:
            second_list.append(curr.value)
            curr = curr.next
            count+=1
        second_list.tail = curr
        second_list.tail.next = head2
        return first_list, second_list


cs = CSLinkedList()
cs.append(10)
cs.append(20)
cs.append(30)
cs.append(40)
cs.append(50)
cs.append(60)
cs.append(70)
print(cs)
first, second = cs.split_list()
print(first)
print(second)
