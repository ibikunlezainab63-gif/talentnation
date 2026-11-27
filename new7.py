matrix = [
    [1, 2, 3, 4, 5],   
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15], 
    [16, 17, 18, 19, 20], 
    [21, 22, 23, 24, 25]
    ]

# def print_matrix_shape(matrix):
#     if not matrix:
#         print(0, 0)
#         return 

# col = 0
# row = len(matrix[0]) if isinstance(matrix)

def multiplication(matrix):
    for i in range(len(matrix)):
        for j in range( i + 1):
             matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for i in range(len(matrix)):
        for j in range(len(matrix) // 2):
                    matrix[i][j], matrix[i][-1-j] = matrix[-j][-1], matrix[i][j]
    return matrix
print(multiplication([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20], [21, 22, 23, 24, 25]]))