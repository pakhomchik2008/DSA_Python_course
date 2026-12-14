# def recursivemethod(n):
#     if n<1:
#         print('n is less that 1')
#     else:
#         recursivemethod(n-1)
#         print(n)
# recursivemethod(1)

# def poweOfTwo(n):
#     if n==0:
#         return 1
#     else:
#         power = poweOfTwo(n-1)
#         return power*2

# print(poweOfTwo(5))

# def powerOfTwoIt(n):
#     i=0
#     power = 1
#     while i<n:
#         power = power * 2
#         i +=1
#     return power

# print(powerOfTwoIt(6))


# def factorial(n):
#     assert n>=0 and int(n) == n, 'the number must be pos integer only'
#     if n in [0,1]:
#         return 1
#     else:
#         return n * factorial(n-1)


# print(factorial(10))


def fibonacci(n):
    assert n>=0 and int(n) == n, 'number must be pos and int'
    if n in [0,1]:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)
print(fibonacci(-1))