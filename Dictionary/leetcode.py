
def count_word_frequency(words):
    seen = dict()
    for word in words:
        if word not in words:
            seen.update(word)
    return seen

words = ['apple', 'orange', 'banana', 'apple', 'orange', 'apple'] 
print(count_word_frequency(words)) 
