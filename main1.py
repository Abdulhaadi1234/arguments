def cube(n):
    return n*n*n
def abc(n):
    if n % 3 == 0:
        return cube(n)
    else:
        return False
print(abc(9))
print(abc(4))