#7

def is_num_palindrome():
    num = int(input("Введите число: "))
    num_text = str(num)
    reversed_num_text = num_text[::-1]
    
    if num_text == reversed_num_text:
        return True
    else:
        return False

print(is_num_palindrome())