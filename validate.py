# check if a number can be placed at a position
def is_valid(board, num, pos):
    row, col = pos

    # check if num already in row
    if num in board[row]:
        return False

    # check column
    for i in range(9):
        if board[i][col] == num:
            return False

    # check the 3x3 box
    box_x = col // 3
    box_y = row // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num:
                return False

    return True  # all good