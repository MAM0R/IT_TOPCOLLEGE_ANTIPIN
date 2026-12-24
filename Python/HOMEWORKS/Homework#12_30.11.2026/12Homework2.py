#2

def sorted_line(numbers):
    num = [int(i) for i in numbers.split()]
    num.sort()
    numbers = ' '.join(map(str, num))
    return numbers

numbers = '1000 37 1 61 21'

print(sorted_line(numbers))