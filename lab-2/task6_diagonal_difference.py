def diagonal_difference(matrix):
    primary = 0
    secondary = 0

    n = len(matrix)

    for i in range(n):
        primary += matrix[i][i]
        secondary += matrix[i][n - i - 1]

    return abs(primary - secondary)


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [9, 8, 9]
]

print(diagonal_difference(matrix))