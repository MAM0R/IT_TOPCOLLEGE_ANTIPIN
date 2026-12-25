#2

print("Программа завершится спустя 5 операций или при вводе 'нет'.")

operations_count = 0

while operations_count < 5:
    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))
    except ValueError:
        print("Ошибка: введите число!")
        continue
    operation = input("Введите операцию (+, -, *, /): ").strip()

    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    elif operation == "*":
        result = a * b
    elif operation == "/":
        if b == 0:
            print("Ошибка: деление на ноль!")
            continue
        else:
            result = a / b
    else:
        print("Неизвестная операция!")
        continue

    print("Результат:", result)
    operations_count += 1

    if operations_count < 5:
        continue_ans = input("Продолжить? (да / нет): ").strip().lower()
        if continue_ans == "нет":
            break