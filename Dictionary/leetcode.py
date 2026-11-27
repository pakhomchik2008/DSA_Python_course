
def count_word_frequency(words):
    new_dict = {key: value for key,value in enumerate(words)}
    return new_dict

words = ['apple', 'orange', 'banana', 'apple', 'orange', 'apple'] 
print(count_word_frequency(words)) 

