#2

def sort_string_numbers(num_str):
    numbers_sort = []
    numbers_sort.append(num_str)
    numbers_sort.sort()
    return numbers_sort

nums = list(map(int, input().split()))

print (sort_string_numbers(nums))