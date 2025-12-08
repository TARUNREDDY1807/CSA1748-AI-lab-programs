# Helper function to check for a terminal state
def check_terminal(b):
    for p in ['X', 'O']:
        if any(all(c==p for c in r) for r in b) or \
           any(all(r[i]==p for r in b) for i in range(3)) or \
           all(b[i][i]==p for i in range(3)) or all(b[i][2-i]==p for i in range(3)):
            return p # Return winner
    if all(c!=' ' for r in b for c in r): return 'Draw'
    return None

def minimax(board, is_maximizing):
    result = check_terminal(board)
    if result == 'X': return 1   # AI (X) wins
    if result == 'O': return -1  # Human (O) wins
    if result == 'Draw': return 0

    scores = []
    for r in range(3):
        for c in range(3):
            if board[r][c] == ' ':
                board[r][c] = 'X' if is_maximizing else 'O'
                scores.append(minimax(board, not is_maximizing))
                board[r][c] = ' ' # Backtrack
    return max(scores) if is_maximizing else min(scores)

