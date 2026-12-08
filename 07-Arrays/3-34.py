def identity_matrix(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

def print_matrix(matrix):
    for row in matrix:
        for item in row:
            print(item, end=" ")
        print()

for size in [3, 4, 5]:
    print(f"Identity matrix ({size}x{size}):")
    print_matrix(identity_matrix(size))
    print()