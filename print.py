# print the sudoku board nicely
def print_board(board):
    for i in range(9):
        row = ""
        for j in range(9):
            val = board[i][j]
            if val == 0:
                row += ". "
            else:
                row += f"{val} "
            
            # add separator every 3 columns
            if (j + 1) % 3 == 0 and j != 8:
                row += "| "
        print(row)
        
        # add horizontal line every 3 rows
        if (i + 1) % 3 == 0 and i != 8:
            print("-" * 21)