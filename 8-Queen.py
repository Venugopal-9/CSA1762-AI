def solve(board, col):
    if col >= 8:
        print(board)
        return True
    for i in range(8):
        if safe(board, i, col):
            board[i] = col
            if solve(board, col+1):
                return True
            board[i] = -1
    return False

def safe(board, row, col):
    for i in range(col):
        if board[row] == i or \
           board[row] - row == i - col or \
           board[row] + row == i + col:
            return False
    return True

board = [-1]*8
solve(board, 0)
