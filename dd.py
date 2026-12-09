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
    
   
    
nums = [2,5,3,4]

pointer = 0
index = 0
index_nums = 0
max = 0
max_index = 0

best = 0
for current_index in range(1,len(nums)):
    if max<nums[current_index]:
        max = nums[current_index]
        max_index = current_index
    current_sum = (current_index-pointer) * min((nums[current_index],nums[pointer]))
    max_sum = (max_index - current_index) * min(nums[current_index],nums[pointer])

    if best<current_index:
        best = current_index
    if best<max_sum:
        best = max_sum

print(best) 