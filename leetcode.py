def binary_search(names, target):
    sorted(names)
    left = 0
    right = len(names) - 1

    while left <= right:
        mid = (left + right) // 2
        if names[mid] == target:
            print(names[mid])
            return True  # found
        elif names[mid] < target:
            left = mid + 1  # search right half
        else:
            right = mid - 1  # search left half

    return False  # not found

# 1000 names: ~10 comparisons
# 1 million names: ~20 comparisons

n = [5,1,3,4,5,100,7]
t = 6
print(binary_search(n,6))