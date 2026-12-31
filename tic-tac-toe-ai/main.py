
# Tic-Tac-Toe AI - minimax, kabhi nahi haarta
def winner(board):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a, b, c in lines:
        if board[a] != ' ' and board[a] == board[b] == board[c]:
            return board[a]
    return 'draw' if ' ' not in board else None

def minimax(board, is_max, alpha=-9, beta=9):
    w = winner(board)
    if w == 'X': return 1
    if w == 'O': return -1
    if w == 'draw': return 0
    if is_max:
        best = -9
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'; best = max(best, minimax(board, False, alpha, beta)); board[i] = ' '
                alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    best = 9
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'; best = min(best, minimax(board, True, alpha, beta)); board[i] = ' '
            beta = min(beta, best)
            if beta <= alpha: break
    return best

def best_move(board, player='X'):
    best_score, move = (-9 if player == 'X' else 9), None
    for i in range(9):
        if board[i] == ' ':
            board[i] = player
            score = minimax(board, player == 'O')
            board[i] = ' '
            if (player == 'X' and score > best_score) or (player == 'O' and score < best_score):
                best_score, move = score, i
    return move

def show(board):
    return '\n'.join(' | '.join(board[r:r+3]) for r in (0, 3, 6))

def demo():
    board = [' '] * 9
    human_moves = [4, 8, 2, 6, 3]  # center, corner... AI phir bhi nahi haarega
    lines = ['Tic-Tac-Toe AI (AI = X, Human = O):']
    for hm in human_moves:
        if winner(board): break
        ai = best_move(board, 'X')
        board[ai] = 'X'
        lines.append(f'AI ne position {ai} par X lagaya')
        if winner(board): break
        if board[hm] == ' ':
            board[hm] = 'O'
            lines.append(f'Human ne position {hm} par O lagaya')
    lines.append(show(board))
    lines.append(f"Result: {winner(board) or 'game jaari'} - AI kabhi nahi haarta!")
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
