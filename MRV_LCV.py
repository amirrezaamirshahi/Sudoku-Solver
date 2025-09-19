import random


def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False
    return True


def find_mrv_lcv(board):
    min_count = 10
    mrv_cell = None
    max_lcv = -1

    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                count = 0
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        count += 1
                if count < min_count:
                    min_count = count
                    mrv_cell = (row, col)
                    max_lcv = calculate_lcv(board, row, col)
                elif count == min_count:
                    lcv = calculate_lcv(board, row, col)
                    if lcv > max_lcv:
                        mrv_cell = (row, col)
                        max_lcv = lcv

    return mrv_cell


def calculate_lcv(board, row, col):
    count = 0
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            count += count_constraints(board, row, col)
            board[row][col] = 0
    return count


def count_constraints(board, row, col):
    constraints = 0
    for i in range(9):
        if board[row][i] == 0:
            constraints += 1
        if board[i][col] == 0:
            constraints += 1

    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == 0:
                constraints += 1

    return constraints


def solve_sudoku(board):
    mrv_cell = find_mrv_lcv(board)
    if not mrv_cell:
        return True

    row, col = mrv_cell
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0
    return False


def read_sudoku_from_file(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    board = []
    for line in lines:
        board.append([int(num) for num in line.split()])
    return board


def input_sudoku_from_user():
    board = []
    print("Enter the Sudoku board row by row. Use 0 for empty cells:")
    for i in range(9):
        row = input(f"Enter row {i + 1}: ").split()
        board.append([int(num) for num in row])
    return board


def generate_random_sudoku():
    board = [[0] * 9 for _ in range(9)]
    for _ in range(17): 
        row, col = random.randint(0, 8), random.randint(0, 8)
        while board[row][col] != 0:
            row, col = random.randint(0, 8), random.randint(0, 8)
        num = random.randint(1, 9)
        if is_valid(board, row, col, num):
            board[row][col] = num
    return board


def print_board(board):
    for row in board:
        print(" ".join(str(num) for num in row))


def main():
    while True:
        print("Sudoku Solver Menu:")
        print("1. Read Sudoku from file")
        print("2. Input Sudoku manually")
        print("3. Generate a random Sudoku")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            
            board = read_sudoku_from_file('sudoku.txt')
        elif choice == '2':
            board = input_sudoku_from_user()
        elif choice == '3':
            board = generate_random_sudoku()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
            continue

        print("Original Sudoku board:")
        print_board(board)

        if solve_sudoku(board):
            print("Solved Sudoku board:")
            print_board(board)
        else:
            print("No solution exists for the provided Sudoku board.")


if __name__ == "__main__":
    main()
