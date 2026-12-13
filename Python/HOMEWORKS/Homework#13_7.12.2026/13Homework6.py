#6

def is_prime_num(number):
    if number <= 1:
        return False
    
    for divider in range(2, number):
        if number % divider == 0:
            return False
    
    return True

print(is_prime_num(7))
print(is_prime_num(10))