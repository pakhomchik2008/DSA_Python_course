
# def count_word_frequency(words):
#     new_dict = {value: len(value) for value in words}
#     return new_dict

# words = ['apple', 'orange', 'banana', 'apple', 'orange', 'apple'] 
# print(count_word_frequency(words)) 

def merge_dicts(dict1, dict2):
    dict3 = dict1
    dict1.update(dict2)

    dict4 = {key:value for key,value in enumerate(dict3)}
    return dict4
     

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'b': 3, 'c': 4, 'd': 5}
print(merge_dicts(dict1,dict2)) 

