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
newTuple = ('a','b','c','d','e')

print(newTuple[1]) 
print(newTuple[-1])
print(newTuple[1:3]) # from 1 to 2 element
print(newTuple[0:3])
