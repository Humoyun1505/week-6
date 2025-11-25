def transpose_matrix(matrix):
    return [[matrix[row][col] for row in range(len(matrix))] for col in range(len(matrix[0]))]
matrix_3x2 = [
    [1, 2],
    [3, 4],
    [5, 6]
]

print(transpose_matrix(matrix_3x2))
matrix_2x2 = [
    ['a', 'b'],
    ['c', 'd']
]
print(transpose_matrix(matrix_2x2))
