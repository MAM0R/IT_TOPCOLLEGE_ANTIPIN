#2

def find_intersection(a, b):
    return a.intersection(b)

a1 = {2, 4, 6, 8, 10}
b1 = {1, 3, 4, 5, 6, 7, 10}

common_intersection = find_intersection(a1, b1)
print("Пересечения:", common_intersection)