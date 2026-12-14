def recursivemethod(n):
    if n<1:
        print('n is less that 1')
    else:
        recursivemethod(n-1)
        print(n)
recursivemethod(5)