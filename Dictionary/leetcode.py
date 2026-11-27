
# def count_word_frequency(words):
#     new_dict = {value: len(value) for value in words}
#     return new_dict

# words = ['apple', 'orange', 'banana', 'apple', 'orange', 'apple'] 
# print(count_word_frequency(words)) 

def merge_dicts(dict1, dict2):
    dict3 = dict()
    for key,values in enumerate(dict1):
        if values not in dict2:
            dict3.update(values)
        dict3[key] = dict1[key]+dict2[key]
    return dict3
        
     

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'b': 3, 'c': 4, 'd': 5}
print(merge_dicts(dict1,dict2)) 

