#3

stock = {}

while True:
    print("1.Добавить \n2.Удалить \n3.Изменить цену \n4.Общая стоимость \n5.Мало на складе \n6.Выход")
    choice = input("Выберите номер действия: ").strip()

    if choice == "1":
        name = input("Название товара: ")
        if not name:
            print("Ошибка: название не может быть пустым!")
            continue
        try:
            quantity = int(input("Количество: "))
            if quantity <= 0:
                print("Ошибка: количество должно быть больше нуля!")
                continue
        except ValueError:
            print("Ошибка: введите целое число!")
            continue
        if name in stock:
            old_quantity, old_price = stock[name]
            stock[name] = (old_quantity + quantity, old_price)
            print(f"Количество товара '{name}' увеличено до {old_quantity + quantity} шт. (цена: {old_price}).")
        else:
            try:
                price = int(input("Цена: "))
                if price < 0:
                    print("Ошибка: цена не может быть отрицательной!")
                    continue
            except ValueError:
                print("Ошибка: введите целое число для цены!")
                continue
            stock[name] = (quantity, price)
            print(f"Товар '{name}' добавлен.")

    elif choice == "2":
        name = input("Введите название товара для удаления: ")
        if name in stock:
            del stock[name]
            print(f"Товар '{name}' удален.")
        else:
            print("Товар не найден.")

    elif choice == "3":
        name = input("Введите название товара: ")
        if not name:
            print("Ошибка: название товара не может быть пустым!")
            continue
        if name not in stock:
            print("Товар не найден.")
            continue
        try:
            new_price = int(input("Новая цена: "))
            if new_price < 0:
                print("Ошибка: цена не может быть отрицательной!")
                continue
        except ValueError:
            print("Ошибка: введите целое число для цены!")
            continue

        quantity, old_price = stock[name]
        stock[name] = (quantity, new_price)
        print(f"Цена товара под названием {name} обновлена до {new_price}.")

    elif choice == "4":
        total = 0
        for quantity, price in stock.values():
            total += quantity * price
        print(f"Общая стоимость товаров: {total}")

    elif choice == "5":
        try:
            limit = int(input("Лимит: "))
        except ValueError:
            print("Ошибка: введите целое число!")
            continue

        found = False
        for name, (quantity, price) in stock.items():
            if quantity < limit:
                print(f"{name}: {quantity} шт. (цена: {price})")
                found = True
        if not found:
            print("Товаров с количеством меньше заданного нет.")

    elif choice == "6":
        break

    else:
        print("Ошибка: выберите пункт от 1 до 6.")