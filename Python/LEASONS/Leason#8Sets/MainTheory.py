"""Создаём множество:"""
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

c = set () #пустое множество
w = set ("Hello") #создание множеств из других типов данных

print(w)
print(a)


"""Перебор словаря:"""
for i in w:
    print (i)


"""Добавление элементов:"""
w.add(12)
print("Новый словарь:", w)


"""Удаление элементов:"""
e1 = w.pop()
print("Удалено: ", e1)

w.remove("e")
print("Новый w, после удаления:", w)


"""Математические операции:"""
union = a.union(b) #объединение a | b
print(union)

intersection = a.intersection(b) #уникальные элементы из (a & b)
print(intersection)

difference = a.difference(b) #уникальные элементы a (a-b)
print(difference)

summeric_difference = a.symmetric_difference(b) #уникальные элементы из a и b (a^b)
print(summeric_difference)