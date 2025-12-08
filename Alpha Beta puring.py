# --- Requires Shared Helper Functions (evaluate, is_full) above ---

# The recursive core algorithm with pruning
def alphabeta(b, depth, alpha, beta, is_max):
    score = evaluate(b)
    if score == 10: return score - depth
    if score == -10: return score + depth
    if is_full(b): return 0

    if is_max:
        best = -1000
        for i in range(3):
            for j in range(3):
                if b[i][j] == '_':
                    b[i][j] = 'X'
                    best = max(best, alphabeta(b, depth + 1, alpha, beta, not is_max))
                    alpha = max(alpha, best)
                    b[i][j] = '_'
                    if beta <= alpha: break # Alpha-Beta Pruning
        return best
    else:
        best = 1000
        for i in range(3):
            for j in range(3):
                if b[i][j] == '_':
                    b[i][j] = 'O'
                    best = min(best, alphabeta(b, depth + 1, alpha, beta, not is_max))
                    beta = min(beta, best)
                    b[i][j] = '_'
                    if beta <= alpha: break # Alpha-Beta Pruning
        return best

# Driver function to find the best move for 'X'
def find_best_move_ab(b):
    best_val = -1000
    best_move = (-1, -1)
    alpha = -1000
    beta = 1000
    for i in range(3):
        for j in range(3):
            if b[i][j] == '_':
                b[i][j] = 'X'
                move_val = alphabeta(b, 0, alpha, beta, False)
                b[i][j] = '_'
                if move_val > best_val:
                    best_move = (i, j)
                    best_val = move_val
                # Important: Update alpha for the root calls
                alpha = max(alpha, best_val) 
    return best_move

# Example Execution
board_ab = [
    ['X', 'O', '_'],
    ['O', 'X', '_'],
    ['_', '_', '_']
]
print(f"Alpha-Beta Best Move for X (row, col): {find_best_move_ab(board_ab)}")