# a dictionary is a collection which is unordered,changable and indexed
# my_dict = {'miller': 'a person who owns or works in a corn mill'}
#miller - key , a person... = value

# myDict['Miller'] = a person who owns ....



#dict() constructor

# my_dict = dict()
# print(my_dict)

# my_dict2 = {}
# print(my_dict2)

#same thing
# time complexity - O(1)
# Space complexity - O(1)


# eng_sp = dict(one='uno',two='dos',three='tres')
# print(eng_sp) #{'one': 'uno', 'two': 'dos', 'three': 'tres'}

# eng_sp1 = {'one':'uno','two':'dos','three':'tres'}
# print(eng_sp1) #{'one': 'uno', 'two': 'dos', 'three': 'tres'}

#time complexity ---> O(n)
#space complexity ---> O(n)


# my_list_of_tuples = [('key','value1'),('key2','value2'),('key3','value3')]
# print(my_list_of_tuples)
# my_dict = dict(my_list_of_tuples)
# print(my_dict)

# eng_sp_list = [('one','uno'), ('two','dos'),('three','tres')]
# eng_sp3 = dict(eng_sp_list)
# print(eng_sp3)


# ------------------------- Dictionary in Memory --------------

# a hash table is a way of doing key-value lookups.
# You store the values in an array,
#  and then use a hash function to find the index of the array cell that corresponds 
# to your key-value pair

#how has function works

# engToSp = {'one':'uno',}

# my_dict = {'name': 'Edy', 'age': 27, 'address': 'London'}
# my_dict['age'] = 27 #updating an element
# print(my_dict)  #{'name': 'Edy', 'age': 27}

# Time complexity: O(1)
# Space compelxity O(1)

# Addition
# my_dict['address'] = 'London'
# print(my_dict)  #{'name': 'Edy', 'age': 27, 'address': 'London'}
# Time complexity: O(1)
# Space complexity: amortized O(1)


# my_dict = {'name': 'Edy', 'age': 27, 'address': 'London'}

# def traverseDict(dict):
#     for key in dict:    
#         print(key,dict[key])    #------>O(1)

# traverseDict(my_dict)

# Time complexity --> O(n)
# Space complexity --> O(1)


# ------------------------------------------- Linear search -------------------------------
# my_dict = {'name': 'Edy', 'age': 27, 'address': 'London'}

# del my_dict['age']
# print(my_dict) #age key is deleted  --------->O(1)

# removed_element = my_dict.pop('age')
# print(removed_element)

# removed_element = my_dict.pop('ageSSSSS',None) # it is not dound so it will return None(or whatever) --->O(1)
# print(removed_element)
#Space complexity -->O(1)


# removed_element1 = my_dict.popitem()
# print(removed_element)
# print(my_dict)

# my_dict.clear() #Clears everything
# print(my_dict)

# Time complexity -> O(n)
# Space complexity ->O(1)


# def searchDict(dict,value):
#     for k in dict:  #---------->O(n)
#         if dict[k] == value:    # ---------> O(1)
#             return k,value  #-------->O(1)
#     return 'value does not exist'

# print(searchDict(my_dict,value=27)) #('age', 27)
# print(searchDict(my_dict,value=25))

# Time complexity ----> O(n)
# Space complexity ---> O(1)

# ---------------------------------------- Dictionary Method -----------------------------

# my_dict = {'name': 'Edy', 'age': 27, 'address': 'London'}
# print(my_dict.pop('name','not'))
#clear()
# my_dict.clear()
# print(my_dict)

#copy()
# dict = my_dict.copy()   # initialized a copy
# print(dict)

# # fromkeys() method
# new_dict = {}.fromkeys([1,2,3],0)
# print(new_dict) # {1: 0, 2: 0, 3: 0}

# new_dict1 = {}.fromkeys([1,2,3])
# print(new_dict1)    # {1: None, 2: None, 3: None}

#get()
#return value for specified key

# print(my_dict.get('age',29)) #it return 27 because 'age' has 27 it ignores 29

# print(my_dict.get('city',29)) 
# print(my_dict.get('city')) 

#items()
# print(my_dict.items())  # dict_items([('name', 'Edy'), ('age', 27), ('address', 'London')])

#keys()
# print(my_dict.keys())   #dict_keys(['name', 'age', 'address'])

#popitem() return and removes an arbitary element
# print(my_dict.popitem())    #('address', 'London')
# print(my_dict)

#setdefault() method return the value of key if key in the dictioary if not inserts key with the value
# print(my_dict.setdefault('name1','added'))
# print(my_dict)  # {'name': 'Edy', 'age': 27, 'address': 'London', 'name1': 'added'} it is added in the end

# pop() - removes and return last element
# print(my_dict.pop('1','not'))

# values() - returns a view object that displays a list object in the dictionary
# print(my_dict.values()) #dict_values(['Edy', 27, 'London'])

# update() - updates dict w an element from another object if the kry is in the dictionary
# new_dict = {'a':1,'b':2,'c':3}
# my_dict.update(new_dict)    # {'name': 'Edy', 'age': 27, 'address': 'London', 'a': 1, 'b': 2, 'c': 3}
# print(my_dict)

# --------------------------- Dictionary Operations / build in functions ---------------------------

# my_dict = {
#     0:'three',
#     1:'five',
#     18:'nine',
#     25:'two',
#     0:'one',
#     0:'four'
# }

# print(0 in my_dict)
# print('three' in my_dict) # in operator work with they keys not with the values

# but if we want to check the value?
# print('three' in my_dict.values())

# len()
# print(len(my_dict)) # it is taken each pair as a 1 element

# all() function
# print(all(my_dict))    #Return True if bool(x) is True for all values x in the iterable. If the iterable is empty, return True.

# All Keys are tRue - True
#All keys are false - false
# one key is true - false
# One key is true - true

#any()
# 1.All keys true - True
# 2.all keys false - false
# print(any(my_dict))

# any([False, True, False])  # True
# all([False, True, False])  # False

# any([False, False, False]) # False
# all([True, True, True])    # True

#sorted()
# print(sorted(my_dict)) # list of sorted keys



# -------------- Dictionary Comprehension ----------------
# import random
# # new_dict = {new_key:new_value for item(key,value) in list(dict.items) if condition}

# city_names = ['Paris','London', 'Rome', 'Berlin']
# city_temps = {city: random.randint(20, 30) for city in city_names}
# print(city_temps)   # {'Paris': 24, 'London': 25, 'Rome': 21, 'Berlin': 28}


# above_25 = {city: temp for (city,temp) in city_temps.items() if temp>25}
# print(above_25) # {'Paris': 29, 'London': 30}


q2 = [{'role':1 , 'bravo': 45}, {'role':2 , 'udduf': 45}]
# del q2[0]
q2.pop(0)
print(q2)