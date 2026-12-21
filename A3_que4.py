def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

x = add_print(5, 3)     # prints 8, but x stores None
print("x is:", x)

y = add_return(5, 3)    # sends 8 back, so y stores 8
print("y * 2 is:", y * 2)