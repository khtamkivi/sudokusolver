# simple test to see if the solver works
from print import print_board
from solver import solve

# test example sudoku found online
board = [
    [2, 0, 0, 0, 0, 9, 1, 0, 0],
    [0, 0, 9, 0, 0, 8, 0, 0, 0],
    [0, 7, 0, 0, 0, 0, 5, 0, 0],
    [0, 5, 0, 3, 0, 4, 0, 9, 0],
    [0, 0, 0, 0, 8, 0, 0, 0, 0],
    [0, 0, 7, 5, 0, 1, 4, 0, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 4],
    [1, 0, 0, 4, 3, 2, 0, 6, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
]

print("Before:")
print_board(board)

if solve(board):
    print("\nAfter:")
    print_board(board)
else:
    print("Couldn't solve it")