
def sum_product(input_tuple):
    sum = 0
    product = 1
    for i in input_tuple:
        sum+=i
    for pr in input_tuple:
        product*=pr
        
    return sum,product
        
input_tuple = (1, 2, 3, 4)
sum_result, product_result = sum_product(input_tuple)
print(sum_result, product_result)  # Expected output: 10, 24