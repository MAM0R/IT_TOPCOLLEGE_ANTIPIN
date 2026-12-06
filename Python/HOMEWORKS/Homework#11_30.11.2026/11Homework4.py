#4

num = input("Введите число: ")

result = ""

for i in num:
    if i != "3" and i != "6":
        result += i

print("Результат:", result)