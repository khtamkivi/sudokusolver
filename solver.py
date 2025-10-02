from validate import is_valid

# find the first empty spot (0 means empty)
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None  # no empty spots


def solve(board):
    empty = find_empty(board)
    if not empty:
        return True  # we're done!
    
    row, col = empty

    # try numbers 1-9
    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            # recursively solve
            if solve(board):
                return True

            # if that didn't work, reset and try next number
            board[row][col] = 0

    return False  # couldn't solve it