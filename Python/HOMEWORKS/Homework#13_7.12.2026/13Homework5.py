#5

def value_sum_in_range(a, b):
    if a > b:
        temp = a
        a = b
        b = temp
    
    total = 0
    
    for i in range(a, b+1):
        total = total + i 
    
    return total

print(value_sum_in_range(2, 8))