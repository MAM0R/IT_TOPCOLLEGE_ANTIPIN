#4

def max_four_nums(a, b, c, d):
    maximum = a
    
    if b > maximum:
        maximum = b
    if c > maximum:
        maximum = c
    if d > maximum:
        maximum = d
    
    return maximum

print(max_four_nums(4, 12, 3, 5))