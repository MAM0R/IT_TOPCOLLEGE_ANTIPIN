#2

def get_even_numbers_between(a, b):
    result = []
    if a > b:
        a = b
        b = a
    for num in range(a + 1, b):
        if num % 2 == 0:
            result.append(num)
    return result

print(get_even_numbers_between(1, 11))