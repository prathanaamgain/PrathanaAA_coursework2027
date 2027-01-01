# Sudoku Solver using Backtracking
board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]
def find_empty():
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None
def is_valid(num, row, col):
    # Check row and column
    for i in range(9):
        if board[row][i] == num:
            return False
        if board[i][col] == num:
            return False
    # Check the 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if board[r][c] == num:
                return False
    return True
def solve_sudoku():
    empty = find_empty()

    if empty is None:
        return True
    row, col = empty
    for num in range(1, 10):
        if is_valid(num, row, col):
            board[row][col] = num
            if solve_sudoku():
                return True
            # Backtrack when the choice leads to no solution
            board[row][col] = 0
    return False
if solve_sudoku():
    print("Sudoku solved successfully:")
    for row in board:
        print(row)
else:
    print("No solution exists.")
