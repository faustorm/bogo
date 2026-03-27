import random

def bogosort(list):
    while not is_sorted(list):
        random.shuffle(list)
        print(list)
    return list
    






def is_sorted(list):
    for i in range(len(list) - 1):
        if list[i] > list[i + 1]:
            return False
    return True


list = [5,6,7,2,3,18,6,9,13,14,4]
print("Original:", list)
sorted_list = bogosort(list)
print("Ordenado:", sorted_list)