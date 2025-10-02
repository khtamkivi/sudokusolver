from validate import is_valid
from solver import solve

# helper class for hints
class HintProvider:
    
    @staticmethod
    def find_hint(board):
        # look for empty cells and find what number can go there
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:  # empty spot
                    for num in range(1, 10):  # try 1-9
                        if is_valid(board, num, (i, j)):
                            # check if this number leads to a solvable sudoku
                            if HintProvider._leads_to_solution(board, i, j, num):
                                return (i, j, num)
        return None
    
    @staticmethod
    def _leads_to_solution(board, row, col, num):
        """
        Check if placing a number at a position leads to a solvable sudoku.
        
        Args:
            board: 9x9 2D list representing the current Sudoku state
            row: row index to place the number
            col: column index to place the number
            num: number to place
            
        Returns:
            bool: True if the sudoku remains solvable, False otherwise
        """
        board_copy = [row_data[:] for row_data in board]  
        board_copy[row][col] = num
        return solve(board_copy)
    
    @staticmethod
    def is_sudoku_complete(board):
        """
        Check if the sudoku is completely solved.
        
        Args:
            board: 9x9 2D list representing the current sudoku state
            
        Returns:
            bool: True if sudoku is complete, False otherwise
        """
        return all(board[i][j] != 0 for i in range(9) for j in range(9))
    
    @staticmethod
    def validate_board_configuration(board):
        """
        Check if the current board configuration is valid according to sudoku rules.
        
        Args:
            board: 9x9 2D list representing the current Sudoku state
            
        Returns:
            tuple: (is_valid, error_message)
        """
        for i in range(9):
            for j in range(9):
                if board[i][j] != 0:
                    # Temporarily remove the number to check if it's valid
                    num = board[i][j]
                    board[i][j] = 0
                    if not is_valid(board, num, (i, j)):
                        board[i][j] = num  # Restore the number
                        return False, f"Invalid sudoku: Number {num} at row {i+1}, column {j+1} violates Sudoku rules."
                    board[i][j] = num  # Restore the number
        return True, "Valid sudoku"
