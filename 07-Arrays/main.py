import MyArrays

numbers = [7, 3, 8, 5, 2]

print("Numbers:", ",".join(str(x) for x in numbers))
print("Second largest number:", MyArrays.second_largest(numbers))
print("Median:", MyArrays.median(numbers))
bounds = MyArrays.min_max(numbers)
print("Smallest and largest number:", f"{bounds[0]},{bounds[1]}")
print("Numbers as a string:", MyArrays.as_string(numbers))