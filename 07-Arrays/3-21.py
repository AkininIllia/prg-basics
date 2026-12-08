arr1 = [3, 5, 1]
arr2 = [7, 3, 8, 5, 2, 1]

is_subset = True
for item in arr1:
    if item not in arr2:
        is_subset = False
        break

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Is subset:", is_subset)