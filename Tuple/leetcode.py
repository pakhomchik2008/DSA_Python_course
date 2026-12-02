
# def sum_product(input_tuple):
#     sum = 0
#     product = 1
#     for i in input_tuple:
#         sum+=i
#     for pr in input_tuple:
#         product*=pr
        
#     return sum,product
        
# input_tuple = (1, 2, 3, 4)
# sum_result, product_result = sum_product(input_tuple)
# print(sum_result, product_result)  # Expected output: 10, 24

# ------------------------------------------------------------------

# def insert_value_front(input_tuple, value_to_insert):
#     # new_t = list(input_tuple)
#     # new_t.insert(0,value_to_insert)
#     # return tuple(new_t)

#     return (value_to_insert,)+input_tuple

# input_tuple = (2, 3, 4)
# value_to_insert = 1
# output_tuple = insert_value_front(input_tuple, value_to_insert)
# print(output_tuple)  # Expected output: (1, 2, 3, 4)

# ------------------------------------------------------------------

# def concatenate_strings(input_tuple):
#     a = ' '.join(input_tuple)
#     return a


# input_tuple = ('Hello', 'World', 'from', 'Python')
# output_string = concatenate_strings(input_tuple)
# print(output_string)  # Expected output: 'Hello World from Python'

# ------------------------------------------------------------------

# def get_diagonal(tup):
#     newt = tuple()
#     for i in tup:
#         newt.__add__(tup[i][i])
#     return newt


# input_tuple = (
#     (1, 2, 3),
#     (4, 5, 6),
#     (7, 8, 9)
# )
# output_tuple = get_diagonal(input_tuple)
# print(output_tuple)  # Expected output: (1, 5, 9)

# ------------------------------------------------------------------

# def get_diagonal(tup):
#     l = tuple()
#     for i in range(len(tup)):
#         l += (tup[i][i],)
#     return l 
#     # l = []
#     # dg = []
#     # for i in tup:
#     #     l.append(i)
#     # for i in range(len(l)):
#     #     dg.append(l[i][i])
#     # return tuple(dg)

# input_tuple = (
#     (1, 2, 3),
#     (4, 5, 6),
#     (7, 8, 9)
# )
# output_tuple = get_diagonal(input_tuple)
# print(output_tuple)  # Expected output: (1, 5, 9)

# ------------------------------------------------------------------

# def common_elements(tuple1, tuple2):
#     return tuple(x for x in tuple1 and x in tuple2)
#     # t3 = tuple1+tuple2
#     # t4 = tuple()
#     # for i in t3:
#     #     if t3.count(i)>1:
#     #         t4+=(i,)


# tuple1 = (1, 2, 3, 4, 5)
# tuple2 = (4, 5, 6, 7, 8)

# output_tuple = common_elements(tuple1, tuple2)
# print(output_tuple)  # Expected output: (4, 5)

# ------------------------------------------------------------------
