# # stack is the data stores items in Last in First Out element(LIFO)

# #push()
# #pop()
# #peek() - return last el, but last element is saved just check the top element
# #isEmpty
# # Delete All 

# # Using Array/List
# # Using Linked List

# # class Stack:
# #     def __init__(self):
# #         self.items = []
# #         self.length = 0

# #     def push(self,element): #pushes el on the top of the stack
# #         self.items.append(element)

# #     def is_empty(self): #check whether is empty
# #         return len(self.items) == 0

# #     def pop(self):      #pop element - removes element and returns it
# #         if self.is_empty():
# #             return 'Stack is empty'
# #         return self.items.pop()
# #     def peek(self):
# #         if self.is_empty():
# #             return 'Stack is empty'
# #         return self.items[-1]
    
# #     def __str__(self):      #Time compl,space compl ---> O(N)
# #         if self.is_empty():
# #             return 'Stack is empty'
# #         values = [str(x) for x in reversed(self.items)]
# #         return '\n'.join(values)
# #     def size(self):
# #         return len(self.items)
# #     def clear(self):
# #         self.items = []


# # my_stack = Stack()
# # my_stack.push(10)
# # my_stack.push(20)
# # my_stack.pop()
# # print(my_stack)
# # print(my_stack.peek())


# # --------------------------------------------- Stack using Linked List -----------------------------

# #linked list -> stack

# class Node:
#     def __init__(self,value):
#         self.value = value
#         self.next = None

# class Stack:
#     def __init__(self):
#         self.top = None
#         self.length = 0

#     def push(self,value):
#         new_node = Node(value)
#         new_node.next = self.top
#         self.top = new_node
#         self.length+=1

#     def pop(self):
#         if self.top is None:
#             return None
#         popped_node = self.top
#         self.top = self.top.next
#         popped_node.next = None
#         self.length -= 1
#         return popped_node
#     def peek(self):
#         return self.peek
    
# new_stack = Stack()
# new_stack.push(50)
# new_stack.push(1)
# print(new_stack.top.value)
# print(new_stack.pop().value)

m = Stack()
m.push('x')
m.push('y')
m.push('z')
while not m.isEmpty():
   m.pop()
   m.pop()