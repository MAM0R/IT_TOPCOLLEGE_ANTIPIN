#4

def compare_lists(list1, list2):
    common = []
    only_first = []
    only_second = []

    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
        elif item not in list2 and item not in only_first:
            only_first.append(item)

    for item in list2:
        if item not in list1 and item not in only_second:
            only_second.append(item)

    return common, only_first, only_second


list1 = ["a", "b", "c", "a"]
list2 = ["b", "d", "c", "e"]
c, f, s = compare_lists(list1, list2)
print("Общие:", c)
print("Только в первом:", f)
print("Только во втором:", s)
