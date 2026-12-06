#2

count = 0

for i in range(100, 1000):
  hundreds = i // 100
  tens = (i // 10) % 10
  units = i % 10
  
  if hundreds == tens or hundreds == units or tens == units:
    count += 1

print("Кол-во чисел:", count)