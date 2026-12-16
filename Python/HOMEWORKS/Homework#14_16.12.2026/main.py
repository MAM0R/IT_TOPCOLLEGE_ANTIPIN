import string_utils
import random_utils
import constants

"""String_utils:"""

text = "CoOl TeXt"
text_upper = string_utils.make_uppercase(text)
print("Было:", text)
print("Стало:", text_upper)

text_length = string_utils.count_chars(text)
print("Кол-во символов:", text_length)

word = "Шалаш"
b_is_palindrom = string_utils.b_is_palindrome(word)
print("Палиндром ли?:", b_is_palindrom)


print("---------------------------------------")


"""Random.utils:"""

random_number = random_utils.random_number(1, 50)
print("Случайное число от 1 до 50:", random_number)

random_list = random_utils.random_list(1, 50, 5)
print("Случайный список из 5 элементов с числами от 1 до 50:", random_list)

numbers = [1, 2, 3, 4, 5, 6, 7]
shuffled_list = random_utils.shuffle_list(numbers)
print("Исходный список:", numbers)
print("Перемешанный список", shuffled_list)


print("---------------------------------------")


"""Constants:"""

circle_radius = 5
circle_area = constants.pi * (circle_radius ** 2)
print(f"Площадь круга с радиусом {circle_radius} = {circle_area}")

mass = 5
energy = mass * (constants.speed_of_light ** 2)
print(f"Энергия покоя (теория относительности): энергия для массы {mass} кг = {energy} Дж")

first_mass = 5
second_mass = 7
distance = 1000

force = constants.gravitational_constant * first_mass * second_mass / (distance ** 2)
print(f"Сила притяжения равна: {force} Н")