#1

def unique_elements(num):
    return set(num)

num_list = [1, 1, 1, 1, 255, 64, 32, 16, 8, 2, 1, 11]

unique = unique_elements(num_list)
print("Уникальные элементы:", unique)