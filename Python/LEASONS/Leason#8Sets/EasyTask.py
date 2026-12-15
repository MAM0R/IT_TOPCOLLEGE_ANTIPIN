#Считайте 2 набора чисел и выведите их
#Объединение по возрастанию.

a = set(input("Введите числа через пробел: ").split)
b = set(input("Введите числа через пробел: ").split)

c = a.union(b)
list_c = []

for i in c:
    list_c.append(i)

list_c.sort()

print(list_c)