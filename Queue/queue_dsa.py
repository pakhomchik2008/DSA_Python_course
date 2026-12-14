# ---------------------------- Queue using simple Python list ----------------------

# class Queue:
#     def __init__(self):
#         self.items = []

#     def __str__(self):
#         values = ''
#         for item in self.items:
#             values += str(item)
#         return ' -> '.join(values)

#     def isEmpty(self):
#         if len(self.items) == 0:
#             return True
#         else:
#             return False
#     def enqueue(self,value): #insert at the end of the list
#         self.items.append(value)
#         return 'element is inserted at the end of the queue'
#     def dequeue(self):
#         if self.isEmpty():
#             return 'it is empty'
#         else:
#             return self.items.pop(0) #0-because o is the lement of 1st element of the list

#     def peek(self):
#         if self.isEmpty():
#             return 'list is empty'
#         else:
#             return self.items[0]

#     def delete(self):
#         self.items = None

    
# queue = Queue()
# print(queue.isEmpty())
# queue.enqueue(50)
# queue.enqueue(1)
# queue.enqueue(5)
# queue.dequeue()
# print(queue)

# ---------------------------- Circular Queue ----------------------

# class Queue:
#     def __init__(self,maxSize):
#         self.items = maxSize *[None]
#         self.maxSize = maxSize
#         self.start = -1
#         self.top = -1

#     def __str__(self):
#         result = ''
#         for item in self.items:
#             result += str(item)
#         return ''.join(result)

#     def isFull(self):
#         if self.top +1 == self.start:
#             return True
#         elif self.start == 0 and self.top == self.maxSize-1:
#             return True
#         else:
#             return False
#     def isEmpty(self):
#         if self.top == -1:
#             return True
#         else:
#             return False
#     def enqueue(self,value):
#         if self.isFull():
#             return 'stack is full'
#         elif self.top+1 == self.maxSize:
#             self.top = 0
#         else:
#             self.top+=1
#             if self.start == -1:
#                 self.start = 0
#         self.items[self.top] = value
#         return 'element is inserted'

#     def dequeue(self):
#         if self.isEmpty():
#             return 'Nothing to dequeue'
#         else:
#             firstElement = self.items[self.start]
#             start = self.start
#             if self.start == self.top:
#                 self.start = -1
#                 self.top = -1
#             elif self.start +1 == self.maxSize:
#                 self.start = 0
#             else:
#                 self.start +=1
#                 self.items[start] = None
#                 return firstElement

#     def peek(self):
#         if self.isEmpty():
#             return 'Nothing to dequeue'
#         else:
#             return self.items[self.start]
#     def delete(self):
#         self.items = self.maxSize *[None]
#         self.top = -1
#         self.start = -1

# ---------------------------- Queue Linked List operations ----------------------

# class Node:
#     def __init__(self,value =None):
#         self.value = value
#         self.next = None

#     def __str__(self):
#         return str(self.value)

# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None

#     def __iter__(self):
#         curNode = self.head
#         while curNode:
#             yield curNode
#             curNode = curNode.next

# class Queue:
#     def __init__(self):
#         self.linkedlist = LinkedList()

#     def __str__(self):
#         values = [str(x) for x in self.linkedlist]
#         return ' '.join(values)  

#     def enqueue(self,value):
#         new_node = Node(value)
#         if self.linkedlist.head == None:
#             self.linkedlist.head = new_node
#             self.linkedlist.tail = new_node
#         else:
#             self.linkedlist.tail.next = new_node
#             self.linkedlist.tail = new_node

#     def isEmpty(self):
#         if self.linkedlist.head.next == None:
#             return True
#         else:
#             return False
        
#     def dequeue(self):
#         if self.isEmpty():
#             return 'nothing to dequeue'
#         else:
#             popped_node = self.linkedlist.head
#             if self.linkedlist.tail == popped_node:
#                 self.linkedlist.head = None
#                 self.linkedlist.tail = None
#             else:
#                 self.linkedlist.head = self.linkedlist.head.next
#             return popped_node
#     def peek(self):
#         if self.isEmpty():
#             return 'there is nothing to peek '
#         else:
#             return self.linkedlist.head

#     def delete(self):
#         self.linkedlist.head = None
#         self.linkedlist.tail = None

# customQueue = Queue()
# customQueue.enqueue(1)
# customQueue.enqueue(5)
# customQueue.enqueue(2)
# print(customQueue.peek())
# print(customQueue)

# ---------------------------- Python Queue Modules ----------------------
# - degue()
# - append()
# - popleft()
# - clear()

# from collections import deque

# customQueue = deque(maxlen=3)

# customQueue.append(1)   #is overwriten
# customQueue.append(2)
# customQueue.append(3)
# customQueue.append(4)

# print(customQueue)
# print(customQueue.popleft()) #2(first element) is removed and returned
# print(customQueue.clear())

# -----------------------------------------------------------------
# FIFO queue
# LIFO queue - Stack
# Priority queue 

# import queue as q

# customQueue = q.Queue(maxsize=3)
# customQueue.put(1)
# customQueue.put(2)
# customQueue.put(3)
# print(customQueue.qsize())
# print(customQueue.empty())
# print(customQueue.full())
# print(customQueue.get()) #return 1st element
# print(customQueue.qsize())

# -------------------------------------- Multiprocessing module ---------------

# from multiprocessing import Queue

# customQueue = Queue(maxsize=3)
# customQueue.put(1)
# print(customQueue.get()) # like dequeue
