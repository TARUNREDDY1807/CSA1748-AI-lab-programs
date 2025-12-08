def print_board(b):
    for row in b: print("|".join(row)); print("-"+"+-"*2)

def check_win(b, p):
    return any(all(c==p for c in row) for row in b) or \
           any(all(row[i]==p for row in b) for i in range(3)) or \
           all(b[i][i]==p for i in range(3)) or all(b[i][2-i]==p for i in range(3))

board = [[' ']*3 for _ in range(3)]
player = 'X'
for _ in range(9):
    print_board(board)
    r, c = map(int, input(f"Player {player}, enter row col (0-2): ").split())
    if board[r][c] == ' ':
        board[r][c] = player
        if check_win(board, player):
            print_board(board); print(f"{player} wins!"); break
        player = 'O' if player == 'X' else 'X'
else: print("Draw!")