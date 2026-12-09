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

# nums = [1,2,3,1,1,3]
# target = 4
# s = {}
# l = 0 
# for i in nums:
#     if target-i in s:
#         l+= s[target-i]
#     s[i] = s.get(i,0)+1
    

# print(s)
# print(l)


# def maxProfit(prices):
#     min = prices[0]
#     max_profit = 0


#     for curr in prices:
#         # Update minimum
#         if min>curr:
#             min = curr
#         if max_profit< curr-min:
#             max_profit = curr-min

#         # Update max_profit

#     return max_profit


# def replaceElements(arr):
#     running_maximum = -1

#     for i in range(len(arr)-1,-1,-1):
#         # Save original value
#         original = arr[i]
#         # Replace current element
#         arr[i] = running_maximum
#         # Update maximum
#         if original>running_maximum:
#             running_maximum = original
#     return arr
    
# n = [1,1,0,1,1,1,1]

# var = 0
# run_max = 0

# for i in n:
#     if i == 1:
#         var+=1
#     else:   
#         if var>run_max:
#             run_max = var
#         var = 0
# if var<run_max:
#     print(run_max)
# else: print(var)


# gain = [2, 3, -1, 4, -5]

# curr = 0
# run_max = 0

# for i in gain:
#     curr+=i
#     if curr>run_max:
#         run_max = curr

# print(run_max)


# nums = [-2,1,-3,4,-1,2,1,-5,4]
# curr = nums[0]
# max = nums[0]
# for i in range(1,len(nums)):
#     curr+=nums[i]
#     if curr < nums[i]:
#         curr = nums[i]
#     if max<curr:
#         max = curr

# print(max)


# prices = [7, 4, 8, 2, 5]
# prices = [2,5,8]
# min_price = prices[0]
# deal = 0

# best_deal = float('-inf')

# for curr in range(1,len(prices)):
#     deal = prices[curr]-min_price
#     if best_deal<deal:
#         best_deal = deal

#     if prices[curr]<min_price:
#         min_price = prices[curr]

# print(best_deal)
    
   
    
# nums = [2,4,5,6]

# pointer = 0
# # for curr_index in range(1,len(nums)):
# #     if nums[max_index]<nums[curr_index]:
# #         max_index = curr_index
# #     if nums[min_index]<nums[max_index]:
# #         min_index = curr_index

# #     do_1 = (curr_index-pointer) * min(nums[curr_index],nums[pointer])
# #     do_2 = (curr_index - max_index) * min(nums[max_index],nums[curr_index])
# #     do_3 = (max(min_index,max_index),min(min_index,max_index)) * min(nums[min_index],nums[max])
# best = 0
# for curr_index in range(1,len(nums)):
#     for pointer in range(curr_index):
#         width = curr_index-pointer
#         area = width * min(nums[pointer], nums[curr_index])
#         best = max(best,area)

# print(best)


# nums = [1,-1,1]


# target = 1
# first = nums[0]
# counter = 0
# best = 0
# for curr in range(1,len(nums)):
#     first+=nums[curr]
#     if first == target:
#         counter = curr
# print(counter)
        
# s = 'abcdgabb'
# g = ''
# best = 0

# for i in s:
#     if i in g:
#         g = g[g.index(i)+1:]
#     g+=i
#     best = max(best,len(g))
# print(best)


# s = ['2','*','2']

# anotehr = []

# a = s.pop(-1)
# b = s.pop(-1)
# c = s.pop(-1)
# print(a)
# print(b)
# d = int((a,b,c))
# print(type(b))


# tokens = ['2','3','+','4','5','+','*']
# result = []
# subres = []
# sub_total = 0

# while len(tokens>1):
#     for key,value in enumerate(tokens):
#         if value in '+-*/':
#             subres = tokens[key - 2:key + 1]
#             left = subres[0]
#             right = subres[1]

#         if value == '+':
#             sub_total = left+right
#         if value == '-':
#             sub_total = left-right
#         if value == '*':
#             sub_total * left+right
#         if value == '/':
#             sub_total = left/right

#     del tokens[key - 2:key + 1]
#     tokens.insert(k-2,sub_total)
#     print(tokens)
#     break
# print(int(tokens[0]))

# inp = ['azzxyy']
# res = []

# for i in inp:
#     for b in i:
#         if res and res[-1] == b:
#             res.pop()
#         else:
#             res.append(b)
# print(''.join(res))


# s = 'ab#c'
# s_s = []
# s_t = []
# t = 'ad#c'

# for i in s:
#     if i =='#':
#         s_s.pop()
#     else: s_s.append(i)
    
# for j in t:
#     if j == '#':
#         s_t.pop()
#     else: s_t.append(j)

# print(s_s)
# print(s_t)
# print(s_s == s_t) 



inp = '([)]'
correct = {'()','[]', '{}'}
stack = []

for char in inp:
    if char in '([{':
        stack.append(char)
    else:
        if not stack or stack[-1] + char not in correct:
            print('false')
        stack.pop()
    print(not stack)
            
