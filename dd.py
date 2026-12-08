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

def rotate_right(nums, k):
    # Идея: сдвиг вправо на k = развернуть всё, затем развернуть первые k и остаток.
    # [1 2 3 4 5], k=2 -> [5 4 3 2 1] -> [4 5 | 3 2 1] -> [4 5 | 1 2 3]
    # O(n) время, O(1) память.
    n = len(nums)
    if n == 0:
        return
    k %= n

    def reverse(lo, hi):
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)
