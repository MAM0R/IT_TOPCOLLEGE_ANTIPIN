#1

lines = []

print("Введите не менее 6 строк: ")

while True:
    text = input()
    if text.strip() == "":
        if len(lines) >= 6:
            break
    lines.append(text)

total_characters = 0

for line in lines:
    total_characters += len(line.replace(" ", ""))

shortest_line = min(lines, key=len)
reversed_line = [f"{line} (длина : {len(line)})" for line in reversed(lines)]

print(f"Всего символов без пробелов: {total_characters}")
print(f"Самая короткая строка: {shortest_line}")
print("Строки в обратном порядке:")
for item in reversed_line:
    print(item)