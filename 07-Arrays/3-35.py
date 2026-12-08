def transpose_matrix(m):
    rows = len(m)
    cols = len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]

def print_matrix(matrix):
    for row in matrix:
        for item in row:
            print(item, end=" ")
        print()

m1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

m2 = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0]
]

m3 = [
    [5, 6, 7, 8]
]

for idx, mat in enumerate([m1, m2, m3], start=1):
    print(f"Matrix {idx} transposed:")
    print_matrix(transpose_matrix(mat))
    print()