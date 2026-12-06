#3

count = 0

for i in range(100, 10000):
    if i < 1000:
        hundreds = i // 100
        tens = (i // 10) % 10
        units = i % 10
        if hundreds == tens and hundreds == units and tens == units:
            count += 1
    
    else:
        thousands = i // 1000
        hundreds = (i // 100) % 10
        tens = (i // 10) % 10
        units = i % 10
        
        if thousands == hundreds and thousands == tens and thousands == units and hundreds == tens and hundreds == units and tens == units:
            count += 1

print("Кол-во чисел с разными цифрами:", count)