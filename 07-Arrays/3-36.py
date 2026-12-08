def flatten(array_2d):
    result = []
    for row in array_2d:
        for item in row:
            result.append(item)
    return result

arr1 = [
    [1, 2, 3],
    [1, 5]
]

arr2 = [
    [4, 5, 6],
    [9, 0, 9, 1, 2]
]

arr3 = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 0, 1, 2],
    [3, 4, 5, 6]
]

print(flatten(arr1))
print(flatten(arr2))
print(flatten(arr3))