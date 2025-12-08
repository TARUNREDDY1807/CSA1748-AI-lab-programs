board = [[0]*8 for _ in range(8)]

def safe(r, c):
    for i in range(r):
        if board[i][c] == 1:
            return False
        
    i, j = r, c
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1; j -= 1

    i, j = r, c
    while i >= 0 and j < 8:
        if board[i][j] == 1:
            return False
        i -= 1; j += 1
    return True

def solve(r):
    if r == 8:   
        return True
    for c in range(8):
        if safe(r, c):
            board[r][c] = 1
            if solve(r+1):
                return True
            board[r][c] = 0    
    return False

if solve(0):
    for row in board:
        print(row)
else:
    print("No solution")
