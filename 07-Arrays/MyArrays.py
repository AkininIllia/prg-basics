def _sort_copy(arr):
    copy = [x for x in arr]
    n = 0
    for _ in copy:
        n += 1
    for i in range(n):
        for j in range(0, n - i - 1):
            if copy[j] > copy[j + 1]:
                copy[j], copy[j + 1] = copy[j + 1], copy[j]
    return copy, n

def second_largest(arr):
    sorted_arr, n = _sort_copy(arr)
    return sorted_arr[n - 2]

def range_diff(arr):
    sorted_arr, n = _sort_copy(arr)
    return sorted_arr[n - 1] - sorted_arr[0]

def median(arr):
    sorted_arr, n = _sort_copy(arr)
    mid = n // 2
    if n % 2 == 1:
        return sorted_arr[mid]
    else:
        return (sorted_arr[mid - 1] + sorted_arr[mid]) / 2

def min_max(arr):
    sorted_arr, n = _sort_copy(arr)
    return [sorted_arr[0], sorted_arr[n - 1]]

def as_string(arr):
    result = ""
    first = True
    for item in arr:
        if not first:
            result += "-"
        result += str(item)
        first = False
    return result