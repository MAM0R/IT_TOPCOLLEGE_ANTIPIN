"""Панграмма:"""

#Проверьте, содержит ли строка все 26 букв английского алфавита.
#Выведите панграмма или не панграмма:

text = "the quick brown fox jumps over the lazy dog"

letters = set(text)
letters.discard(" ")
print(letters)

if len(letters) == 26:
    print("Это панграмма")
else:
        print("Это НЕ панграмма")
        
print("Букв использовано:", len(letters))