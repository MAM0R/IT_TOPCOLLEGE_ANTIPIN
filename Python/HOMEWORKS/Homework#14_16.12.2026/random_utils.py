import random

def random_number(min_v, max_v):
    return random.randint(min_v, max_v)

def random_list(min_v, max_v, length):
    random_numbers = []
    
    for i in range(length):
        number = random.randint(min_v, max_v)
        random_numbers.append(number)
    
    return random_numbers

def shuffle_list(items):
    shuffled_items = items.copy()
    random.shuffle(shuffled_items)
    return shuffled_items