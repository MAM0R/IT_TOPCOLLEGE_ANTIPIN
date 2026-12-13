#2

def odd_numbers(a, b):
    if a > b:
        temp = a
        a = b
        b = temp

    for i in range (a + 1, b):
        if i % 2 != 0:
            print(i)

odd_numbers(1, 12)