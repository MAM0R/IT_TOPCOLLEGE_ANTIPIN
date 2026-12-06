#1

def find_min_in_list(numbers):
    minimal = min(numbers)
    return numbers.index(minimal)

numbers_list = [8, 4, 2, 8, 10]
print(find_min_in_list(numbers_list))