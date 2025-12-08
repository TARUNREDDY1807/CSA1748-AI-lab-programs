A = [[1, 2], [3, 4]]
transpose = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        transpose[j][i] = A[i][j]

print("Transpose:", transpose)