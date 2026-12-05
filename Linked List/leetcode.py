# import math

# class Node:
#     def __init__(self, value):
#         self.value = value
#         self.next = None

# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#         self.length = 0

#     def append(self, value):
#         new_node = Node(value)
#         if self.head == None:
#             self.head = new_node
#             self.tail = new_node
#         else:
#             self.tail.next = new_node
#             self.tail = new_node
#         self.length+=1

#     def remove(self, index):
#         if index < 0 or index >= self.length:
#             return None
    
#         # if node to be removed is the head node
#         elif index == 0:
#             popped_node = self.head
#             if self.length == 1:
#                 self.head = None
#                 self.tail = None
#             else:
#                 self.head = self.head.next
#             popped_node.next = None
#             self.length -= 1
#             return popped_node
    
#         else:
#             temp = self.head
#             for _ in range(index - 1):
#                 temp = temp.next
    
#             popped_node = temp.next
            
#             # if node to be removed is the tail node
#             if popped_node.next is None:
#                 self.tail = temp
    
#             temp.next = temp.next.next
#             popped_node.next = None
#             self.length -= 1
#             return popped_node

#     # def reverse(self):
#     #     previous = None
#     #     current = self.head
#     #     for _ in range(self.length):
#     #         next_node = current.next
#     #         current.next = previous
#     #         previous = current
#     #         current = next_node

#     #     self.head = self.tail
#     #     self.head = previous

#     def reverse(self):
#         previous = None
#         current = self.head   
#         for _ in range(self.length):
#             next_node = current.next
#             current.next = previous
#             previous = current
#             current = next_node
#         self.tail = self.head
#         self.head = previous
    
#     def find_middle(self):
#         slow = self.head
#         fast = self.head
#         while fast is not None and fast.next is not None:
#             slow = slow.next
#             fast = fast.next.next
#         return slow

#     def remove_duplicates(self):
#         if self.head is None:
#             return False
#         seen = {self.head.value}
#         current = self.head
#         while current.next is not None:
#             if current.next.value in seen:
#                 current.next = current.next.next
#                 self.length -= 1
#             else:
#                 seen.add(current.next.value)
#                 current = current.next
#         self.tail = current

#     def __str__(self):
#         values = []
#         temp = self.head
#         while temp is not None:
#             values.append(str(temp.value))
#             temp = temp.next
#         return ' -> '.join(values)


# new_l_l = LinkedList()
# new_l_l.append(10)
# new_l_l.append(20)
# new_l_l.append(10)
# new_l_l.append(20)
# new_l_l.append(30)
# new_l_l.append(30)
# print(new_l_l)
# new_l_l.remove_duplicates()
# print(new_l_l)

# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# class Solution(object):
#     def deleteDuplicates(self, head):
#         current = head
#         l = set()
#         l.add(current.val)
#         while current.next is not None:
#             if current.next.val in l:
#                 current.next = current.next.next
#             else:
#                 l.add(current.next.val)
#                 current = current.next
#         return head
       


# head = [1,1,2,3,3]

# solution = Solution()
# print(solution.deleteDuplicates(head))

# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# class Solution(object):
#     def removeElements(self, head, val):
#         curr = head
#         while curr is not None and curr.next is not None:
#             if curr.next.val == val:
#                 curr.next = curr.next.next
#             else:
#                 curr = curr.next
#         return head

# head = ListNode(1)
# head.next = ListNode(2)
# head.next.next = ListNode(6)

# val = 6

# sol = Solution()
# sol.removeElements(head, val)



class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def reverseList(self, head):
        previous = None
        current = head
        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous


# Тест-кейс: [1, 2, 3] -> [3, 2, 1]
head = ListNode(1, ListNode(2, ListNode(3)))
result = Solution().reverseList(head)

# Вывод результата в консоль
curr = result
while curr is not None:
    print(curr.val, end=" -> " if curr.next else "\n")
    curr = curr.next


 def reverseList(self, head):
        prev_node = None
        curr_node = head
 
        while curr_node is not None:
            next_node = curr_node.next
            curr_node.next = prev_node
            prev_node = curr_node
            curr_node = next_node