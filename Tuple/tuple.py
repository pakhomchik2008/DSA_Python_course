# -----------------------------------------------------------------------
#A tuple is an immutable sequence of Python objects
# Tuples are also comparable and hashable

# t = 'a','b','c','d','e'
# t = ('a','b','c','d','e')

# -----------------------------------------------------------------------

# newTuple= 'a','b','c','d','e'
# newTuple1 = ('a','b','c','d')
# newTuple2 = ('a',)
# newT = tuple('abcde')

# print(newTuple1)
# print(newTuple2)
# print(newT)         # ('a', 'b', 'c', 'd', 'e')

# time complexity O(1)
# Space complexity: O(n)

# -----------------------------------------------------------------------

# how to access eements of tuple
# newTuple = ('a','b','c','d','e')

# # newTuple[0] = 'f' #errors, tuples are immutable
# print(newTuple[1]) 
# print(newTuple[-1])
# print(newTuple[1:3]) # from 1 to 2 element
# print(newTuple[0:3])

# -----------------------------------------------------------------------
# how to traverse a tuple

# newTuple = ('a','b','c','d','e')

# for i in newTuple:
#     print(i)

# for i in range(len(newTuple)):  # by index
#     print(newTuple[i])

# Time compelxity - O(n)
# Space complexity - O(1)

# -----------------------------------------------------------------------

# Search for an element in tuple
# newTuple = ('a','b','c','d','e')
# print('a' in newTuple)
# print('f' in newTuple)
# # Time complexity -> O(n)

# # index method
# print(newTuple.index('c'))
# # Time complexity -> O(n)

# # custom way
# def searchTuple(p_tuple,element):
#     for i in range(0,len(p_tuple)):
#         if p_tuple[i] == element:
#             return f'the element is found at {i} index'
#     return 'The element is not found'

# print(searchTuple(newTuple,'b'))
# Time complexity -> O(n)
# Space complexity -> O(1)

# -----------------------------------------------------------------------

myTuple = (1,4,3,2,5)
myTuple1 = (1,2,6,9,8,7)

#concatination
print(myTuple+myTuple1)

# # start operator
# print(myTuple * 4)

# # in - whether exist or no
# print(4 in myTuple)

# # count() method
# print(myTuple(2))

# #index() method
# print(myTuple.index(4))

# # len() method
# print(len(myTuple))

# # max() and min() method
# print(max(myTuple1))
# print(min(myTuple1))

# # tuple() method (list to tuple)
# print(tuple([1,2,3,4]))

# ---------------------------------- Tuple vs List -----------------------

# list1 = [0,1,2,3,4,5,6,7]
# tuple1 = 0,1,2,3,4,5,6,7

# list -----------------------------------
# list1[1] = 3
# list1 = [7,6,5,4,3,2,1,0] # we can reasign 
# del list1[0]
# tuple1[1]=3
# print(list1)

# tuple -------------------------------------
# tuple1[1]=3
# print(tuple1) # we cannot change it is immutable
# tuple1 = 7,8,9,0 # we can reasing
# print(tuple1)
# del tuple1[0] # it is not possible

# - Tuples can be stored in Lists
# - Lists can be stored in Tuples

# list1 = [(1,2),(9,0),(3,4)]
# tuple1 = ([1,2],[3,4],[5,6])
# tuple2 = ((1,2),(3,4),(5,6))
# print(list1)
# print(len(tuple1))
# print(tuple2)
# both tuples and lists can be nested
# - we generally use tuples for different data types and lists for similar data types
# - iterating through a tuple is faster than with list
# - tuples that contain immutable elements can be used as a key for a dictionary
# - if u have data taht doesnt change, implementing it as a tuple will guarantee that it remains write-protected
 
# -------------------------------------------------------------------------------

# init_tuple_a = 1, 2
# init_tuple_b = (3, 4)
 
# [print(sum(x)) for x in [init_tuple_a + init_tuple_b]]
# -------------------------------------------------------------------------------

init_tuple = [(0, 1), (1, 2), (2, 3)]
 
result = sum(n for _, n in init_tuple)
result = sum()
print(result)