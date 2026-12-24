#1

def min_index(item):
    if not item:
        return None
    mini = 0
    for i in range(1, len(item)):
        if item [i] < item [mini]:
            mini = i
    return mini

print(min_index([1000, 37, 1, 61, 21]))