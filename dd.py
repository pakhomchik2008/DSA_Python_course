# def second_largest(nums):
#     max = float('-inf')
#     s_m = float('-inf')
#     for i in nums:
#         if max<i:
#             s_m = max
#             max = i
#         elif i<max and i>s_m:
#             s_m = i
        
#     if s_m == float('-inf'):
#         return None
   
#     return s_m

# nums = [7,7,7]
# print(second_largest(nums))

# a = [2, 1, 3, 5, 3, 2] 
# s = {}
# for i in a:
#     if i not in s:
#         s[i] = s.get(i,0)+1
#     else:
#         print(i)
#         break
# def first_duplicate(ids):
#     s = {}
#     for i in ids:
#         if i not in s:
#             s[i] = s.get(i,0)+1
#         else:
#             print(i)
#             break

# n = [[5,5],]

# first_duplicate(n)

nums = [1, 5, 7, -1, 5]
s = {}
for i in nums:
    if i not in s:
        s[i] = s.get(i,0)+1
print(s)
for k,v in s.items():
    print(k,v)
    
