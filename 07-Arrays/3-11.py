def bubblesort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array

arr1 = [64, 34, 25, 12, 22, 11, 90]
arr2 = [5, 1, 4, 2, 8]
arr3 = [10, -2, 33, 0, 7]

print("Original 1:", arr1)
print("Sorted 1:  ", bubblesort(arr1.copy()), "\n")

print("Original 2:", arr2)
print("Sorted 2:  ", bubblesort(arr2.copy()), "\n")

print("Original 3:", arr3)
print("Sorted 3:  ", bubblesort(arr3.copy()))