#4

def find_difference(a, b):
    return a.difference(b)

a = {1, 2, 3, 5, 6, 11, 22, 33}
b = {1, 2, 3, 4, 5, 7, 11, 23, 34}

diff = find_difference(a, b)
print("Разность первого множества относительно второго:", diff)