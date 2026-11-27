
def count_word_frequency(words):
    new_dict = {value: len(value) for value in words}
    return new_dict

words = ['apple', 'orange', 'banana', 'apple', 'orange', 'apple'] 
print(count_word_frequency(words)) 

