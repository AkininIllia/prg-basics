arr = [15, 8, 31, 47, 2, 19]
print("Original array:", arr)
arithmetic_mean = 0
for i in arr:
    arithmetic_mean += i
arithmetic_mean /= len(arr)
print("Arithmetic mean:", arithmetic_mean)