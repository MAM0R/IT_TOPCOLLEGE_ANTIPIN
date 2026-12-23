#3

def find_union(a, b):
    return a.union(b)

a = {1, 3, 5, 7}
b = {2, 4, 5, 6}

cool_union = find_union(a, b)
print("Объединения:", cool_union)