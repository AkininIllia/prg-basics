import random

def rand_elem(array):
    index = random.randint(0, len(array) - 1)
    return array[index]

arr = [10, 20, 30, 40, 50, 60]

print(rand_elem(arr))
print(rand_elem(arr))
print(rand_elem(arr))