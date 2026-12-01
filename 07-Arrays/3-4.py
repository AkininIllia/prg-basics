arr = [-15, 8, -31, 47, -2, 19]
minimum = arr[0]
maximum = arr[0]
for i in arr:
    if i < minimum:
        minimum = i
    if i > maximum:
        maximum = i

print("Minimum:", minimum)
print("Maximum:", maximum)