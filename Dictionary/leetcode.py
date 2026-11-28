# --------------------------------------------------------------------------------
# def count_word_frequency(words):
#     new_dict = {value: len(value) for value in words}
#     return new_dict

# words = ['apple', 'orange', 'banana', 'apple', 'orange', 'apple'] 
# print(count_word_frequency(words)) 

# --------------------------------------------------------------------------------
# def merge_dicts(dict1, dict2):
#     result = dict1.copy()
#     for key,value in dict2.items():
#         result[key] = result.get(key,0)+value
#     return result


# dict1 = {'a': 1, 'b': 2, 'c': 3}
# dict2 = {'b': 3, 'c': 4, 'd': 5}
# # print(merge_dicts(dict1,dict2)) 

# result = dict1.copy()
# print(result.get('b',0)+2)


# --------------------------------------------------------------------------------
# def merge_dicts(dict1, dict2):
#     dict3 = dict1.copy()
#     for key,value in dict2.items():
#         dict3[key] = dict3.get(key,0)+value


# dict1 = {'a': 1, 'b': 2, 'c': 3}
# dict2 = {'b': 3, 'c': 4, 'd': 5}
# merge_dicts(dict1, dict2)

# --------------------------------------------------------------------------------
# def max_value_key(my_dict):
#     return max(my_dict, key=my_dict.get)
#     # max = 0
#     # max_key = ''
#     # for key,item in my_dict.items():
#     #     if max<item:
#     #         max = item
#     #         max_key = key
#     # return max_key

    

# my_dict = {'a': 5, 'b': 9, 'c': 2}
# # print(my_dict = 5)
# print(max_value_key(my_dict))

# --------------------------------------------------------------------------------

# def reverse_dict(my_dict):
#     # new_dict = dict()
#     # for key,value in my_dict.items():
#     #     new_dict[value] = key
#     # return new_dict

#     new_dict = {v:k for k,v in my_dict.items()}
#     return new_dict

# my_dict = {'a': 1, 'b': 2, 'c': 3}
# print(reverse_dict(my_dict))

# --------------------------------------------------------------------------------

# def filter_dict(my_dict, condition):
#     for key,value in my_dict.items():
#         if 

# --------------------------------------------------------------------------------

# my_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4} 
# new_dict = dict()
# for k,v in my_dict.items():
#     print(k,v)
#     if 
#         new_dict[k] = v

# print(new_dict) 

# filtered_dict = filter_dict(my_dict, lambda k, v: v % 2 == 0)

# def filter_dict(my_dict, condition):
#     new_dict = dict()
#     for k,v in my_dict.items():
#         if condition(k,v):
#             new_dict[k]=v
#     return new_dict


# def filter_dict(my_dict, condition):
#     return {k: v for k, v in my_dict.items() if condition(k, v)}     

# my_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4} 
# filtered_dict = filter_dict(my_dict, lambda k, v: v % 2 == 0) 
# print(filtered_dict)

# ------------------------------------------------------------------------------


        
# def check_same_frequency(list1, list2):
#     dict1 = dict()
#     dict2 = dict()

#     for i in list1:
#         dict1[i] = dict1.get(i,0)+1
#     for j in list2:
#         dict2[j] = dict2.get(j,0)+1
    
list1 = [1, 2, 3, 2, 1]
list2 = [1, 2, 3, 2, 1]

dict1 = dict()
dict2 = dict()

for i in list1:
    dict1[i] = dict1.get(i,0)+1
for j in list2:
    dict2[j] = dict2.get(j,0)+1

print(all(dict1,dict2))
print(dict1)
print(dict2)
# print(check_same_frequency(list1, list2))

