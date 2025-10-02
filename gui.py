import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # for the logo
from solver import solve
from hint import HintProvider

# TODO: maybe add more features later?

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("")  
        self.entries = []  # store all the entry widgets

        # create the interface
        self.create_header()
        self.create_grid()
        self.create_buttons()

        self.create_header()
        self.create_grid()
        self.create_buttons()

    def create_header(self):
        # try to load the logo
        try:
            image = Image.open("postimees_logo.png")  # logo file
            image = image.resize((210, 70), Image.Resampling.LANCZOS)  # make it a bit smaller
            self.logo_photo = ImageTk.PhotoImage(image)
            
            logo_label = tk.Label(self.root, image=self.logo_photo, bg='white')
            logo_label.grid(row=0, column=0, columnspan=9, pady=(5, 5))
            
        except:
            print("Couldn't load logo, using text instead")
            # just use text if image doesn't work
            logo_label = tk.Label(self.root, text="POSTIMEES", font=('Arial', 30, 'bold'), bg='white')
            logo_label.grid(row=0, column=0, columnspan=9, pady=(10, 5))
        
        # add subtitle
        title_label = tk.Label(self.root, text="Sudoku Solver", 
                              font=('Arial', 18, 'bold'), 
                              fg="#03374A", 
                              bg='white')
        title_label.grid(row=1, column=0, columnspan=9, pady=(0, 10))

    def validate_input(self, char):
        # only allow digits 1-9
        return char.isdigit() and '1' <= char <= '9'

    def on_key_press(self, event, row, col):
        # handle arrow keys
        if event.keysym in ['Up', 'Down', 'Left', 'Right']:
            new_row, new_col = row, col
            
            if event.keysym == 'Up' and row > 0:
                new_row = row - 1
            elif event.keysym == 'Down' and row < 8:
                new_row = row + 1  
            elif event.keysym == 'Left' and col > 0:
                new_col = col - 1
            elif event.keysym == 'Right' and col < 8:
                new_col = col + 1
            
            if (new_row, new_col) != (row, col):  # if position changed
                self.entries[new_row][new_col].focus_set()
                return "break"
        
        # handle number input
        elif event.char and event.char.isdigit() and '1' <= event.char <= '9':
            event.widget.delete(0, tk.END)  # clear old content
            event.widget.insert(0, event.char)  # add new number
            return "break"
        
        # handle backspace/delete to clear cell
        elif event.keysym in ['BackSpace', 'Delete']:
            event.widget.delete(0, tk.END)
            return "break"
        
        # block all other characters
        else:
            return "break"

    def on_focus_in(self, event, row, col):
        """Highlight the cell when it gains focus"""
        event.widget.configure(bg='#E3F2FD')  # light blue background
    
    def on_focus_out(self, event, row, col):
        """Remove highlight when cell loses focus"""
        event.widget.configure(bg='white')  # back to white background

    def create_grid(self):
        # register validation function
        vcmd = (self.root.register(self.validate_input), '%S')
        
        for i in range(9):
            row_entries = []
            for j in range(9):
                # create frame for each cell - make it square
                frame = tk.Frame(self.root, borderwidth=1, relief="solid", bg='white', 
                               width=45, height=45)
                frame.grid_propagate(False)  # prevent frame from shrinking

                # calculate padding for 3x3 box separation
                # add extra padding at the start of each 3x3 box (columns 3 and 6)
                padx_left = 15 if j % 3 == 0 and j > 0 else (5 if j == 0 else 1)
                pady_top = 15 if i % 3 == 0 and i > 0 else (5 if i == 0 else 1)

                # right and bottom padding - add edge padding for last column/row
                padx_right = 5 if j == 8 else 1
                pady_bottom = 5 if i == 8 else 1
                
                frame.grid(row=i+2, column=j, 
                          padx=(padx_left, padx_right), 
                          pady=(pady_top, pady_bottom))

                entry = tk.Entry(frame, font=('Arial', 18), justify='center',
                               borderwidth=0.25, highlightthickness=0, bg='white',
                               validate='key', validatecommand=vcmd)
                entry.place(relx=0.5, rely=0.5, anchor='center', relwidth=0.8, relheight=0.8)
                
                # bind key events for navigation and input handling
                entry.bind('<KeyPress>', lambda e, r=i, c=j: self.on_key_press(e, r, c))
                
                # bind focus events for cell highlighting
                entry.bind('<FocusIn>', lambda e, r=i, c=j: self.on_focus_in(e, r, c))
                entry.bind('<FocusOut>', lambda e, r=i, c=j: self.on_focus_out(e, r, c))
                
                row_entries.append(entry)
            self.entries.append(row_entries)

    def create_colored_button(self, parent, text, command, bg_color, fg_color='white', width=100, height=35):
        """Create a custom colored button using Canvas"""
        canvas = tk.Canvas(parent, width=width, height=height, highlightthickness=0)
        
        # create the button background
        canvas.create_rectangle(2, 2, width-2, height-2, fill=bg_color, outline=bg_color)
        
        # add text
        canvas.create_text(width//2, height//2, text=text, fill=fg_color, 
                          font=('Arial', 14, 'bold'))
        
        # bind click event
        canvas.bind("<Button-1>", lambda e: command())
        canvas.bind("<Enter>", lambda e: canvas.configure(cursor="hand2"))
        canvas.bind("<Leave>", lambda e: canvas.configure(cursor=""))
        
        return canvas

    def create_buttons(self):
        # create a frame for buttons to center them properly
        button_frame = tk.Frame(self.root)
        button_frame.grid(row=12, column=0, columnspan=9, pady=20)
        
        # create custom colored buttons
        solve_button = self.create_colored_button(button_frame, "Solve", self.solve_sudoku, "#009BD1")
        solve_button.grid(row=0, column=0, padx=5)

        hint_button = self.create_colored_button(button_frame, "Hint", self.give_hint, "#FFFFFF", fg_color='black')
        hint_button.grid(row=0, column=1, padx=5)

        clear_button = self.create_colored_button(button_frame, "Clear", self.clear_grid, "#FFFFFF", fg_color='black')
        clear_button.grid(row=0, column=2, padx=5)

        exit_button = self.create_colored_button(button_frame, "Exit", self.root.quit, "#F44336")
        exit_button.grid(row=0, column=3, padx=5)

    def get_board(self):
        board = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get().strip()
                if val == "":
                    row.append(0)
                elif val.isdigit() and 1 <= int(val) <= 9:
                    row.append(int(val))
                else:
                    # invalid input - show error and return None
                    messagebox.showerror("Invalid Input", 
                                       f"Invalid value '{val}' at row {i+1}, column {j+1}. "
                                       "Please enter numbers 1-9 or leave empty.")
                    return None
            board.append(row)
        return board

    def update_board(self, board):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)
                if board[i][j] != 0:
                    self.entries[i][j].insert(0, str(board[i][j]))

    def solve_sudoku(self):
        board = self.get_board()
        if board is None:
            return  # invalid input detected
        
        # validate the initial sudoku configuration
        is_valid_sudoku, message = HintProvider.validate_board_configuration(board)
        if not is_valid_sudoku:
            messagebox.showerror("Invalid sudoku", message)
            return
        
        # try to solve the sudoku
        try:
            if solve(board):
                self.update_board(board)
                #messagebox.showinfo("Success", "sudoku solved successfully!")
            else:
                messagebox.showerror("No Solution", "No solution exists for this sudoku.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while solving: {str(e)}")

    def clear_grid(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)

    def give_hint(self):
        """Find and place one valid number on the board as a hint"""
        board = self.get_board()
        if board is None:
            return  # invalid input detected
        
        # validate the initial sudoku configuration
        is_valid_sudoku, message = HintProvider.validate_board_configuration(board)
        if not is_valid_sudoku:
            messagebox.showerror("Invalid sudoku", message)
            return
        
        # check if sudoku is already complete
        if HintProvider.is_sudoku_complete(board):
            messagebox.showinfo("Complete", "The sudoku is already solved!")
            return
        
        # find a hint
        hint = HintProvider.find_hint(board)
        if hint:
            row, col, num = hint
            # place the hint
            self.entries[row][col].delete(0, tk.END)
            self.entries[row][col].insert(0, str(num))
            self.entries[row][col].config(bg='lightblue')  # highlight the hint with blue background
            
            # reset highlight after 5 seconds and keep text black
            self.root.after(5000, lambda: self.entries[row][col].config(bg='white'))
        else:
            messagebox.showinfo("No Hint", "No valid hint available. Check your current configuration.")
