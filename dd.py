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

k = 2
nums = [1, 2,3,4,5]

for i in range(k):
    
    if k<len(nums):
        nums[i],nums[-i-1] = nums[-i-1],nums[i]
    else:
        nums.reverse()

print(nums)

