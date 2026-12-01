tuple = (50, 20, 40, 50, 30, 50)
value = int(input("Enter a value: "))
number = 0
for item in tuple:
    if item == value:
        number += 1
print(f"The value {value} appears {number} times in the tuple.")