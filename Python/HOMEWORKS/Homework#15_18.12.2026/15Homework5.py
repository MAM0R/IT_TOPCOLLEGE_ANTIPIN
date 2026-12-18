#5

numbers = {"a": 10, "b": 25, "c": 7}
max_value = max(numbers.values())

for key in numbers:
    if numbers[key] == max_value:
        print(key)
