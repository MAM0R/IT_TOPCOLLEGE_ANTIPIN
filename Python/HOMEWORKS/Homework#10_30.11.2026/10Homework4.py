#4

def get_minimum():
    n1 = int(input("Введите 1-ое число: "))
    n2 = int(input("Введите 2-ое число: "))
    n3 = int(input("Введите 3-ье число: "))
    n4 = int(input("Введите 4-ое число: "))
    n5 = int(input("Введите 5-ое число: "))
    
    return min(n1, n2, n3, n4, n5)

print(get_minimum())