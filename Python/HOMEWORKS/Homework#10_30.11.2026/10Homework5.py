#5

def range_product_multiply():
    a = int(input("Введите начало диапазона: "))
    b = int(input("Введите конец диапазона: "))
    
    product = 1
    for i in range(a, b+1):
        product *= i
    
    return product

print(range_product_multiply())