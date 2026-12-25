list1 = [1, 2, 3]
list2 = 0
list2 = list1      # list2 points to same list as list1
list2.append(4)     # Modifying through list2
print(list1)        # [1, 2, 3, 4] - list1 shows the change!
print(list2)