
def make_uppercase(text):
    return text.upper()

def count_chars(text):
    return len(text)

def b_is_palindrome(word):
    normal_word = word.lower()
    return normal_word == normal_word[::-1]