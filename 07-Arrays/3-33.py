def print_array(array):
    for row in array:
        for item in row:
            print(item, end=" ")
        print()

arr = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15]
]

print("Before:")
print_array(arr)

for row in arr:
    row[0], row[-1] = row[-1], row[0]

print("\nAfter:")
print_array(arr)