#6.1

import random

hp = 80
gold = 0
steps = 0

while hp > 0 and gold < 100:
    print(f"\nШаг {steps + 1} / Здоровье: {hp} / Золото: {gold}")
    print("1.Открыть сундук  2.Атаковать монстра  3.Отдохнуть")
    action = input("Ваш выбор: ").strip()

    if action == "1":
        found_gold = random.randint(10, 35)
        trap_damage = random.randint(5, 25)
        gold += found_gold
        hp -= trap_damage
        print(f"Найдено золота: + s{found_gold}, урон от ловушки: - {trap_damage}")

    elif action == "2":
        loot = random.randint(20, 45)
        damage = random.randint(10, 30)
        gold += loot
        hp -= damage
        print(f"Победа над монстром! Золото: + {loot}, получено урона: - {damage}")

    elif action == "3":
        heal = random.randint(10, 25)
        cost = min(gold, random.randint(5, 10))
        hp = min(100, hp + heal)
        gold -= cost
        print(f"Вы отдохнули: +{heal} здоровья (текущее: {hp}), потрачено золота: - {cost}")

    else:
        print("Ошибка! Неверный выбор. Введите 1, 2 или 3.")
        continue

    steps += 1

if hp > 0 and gold >= 100:
    print(f"\nПобеда! Вы набрали {gold} золота за {steps} шагов.")
else:
    print(f"\nПоражение! Здоровье упало до {hp}. Сделано шагов: {steps}.")