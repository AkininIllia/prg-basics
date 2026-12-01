arr = [1, 2, 3, 4, 5]
value = int(input("Enter a value: "))
new_arr = [x for x in arr if x > value]
print(new_arr)