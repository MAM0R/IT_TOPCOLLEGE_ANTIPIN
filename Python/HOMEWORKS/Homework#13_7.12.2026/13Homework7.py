#7

def is_lucky_number(number):
    if number < 100000 or number > 999999:
        return False
    
    digit1 = number // 100000
    digit2 = number // 10000 % 10
    digit3 = number // 1000 % 10
    digit4 = number // 100 % 10
    digit5 = number // 10 % 10
    digit6 = number % 10
    
    first_num = digit1 + digit2 + digit3
    second_num = digit4 + digit5 + digit6
    
    if first_num == second_num:
        return True
    else:
        return False

print(is_lucky_number(123420))  
print(is_lucky_number(723422)) 