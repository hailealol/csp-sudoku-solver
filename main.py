import time

def build_sudoku_board(puzzle):
    for row in range(9):
        if row % 3 == 0 and row != 0:
            print("—————————————————————")
        for col in range(9):
            if col % 3 == 0 and col != 0:
                print("|", end=" ")
            if puzzle[row][col] == 0:
                print(".", end=" ")
            else:
                print(puzzle[row][col],end=" ")
        print()

def is_valid(puzzle, row, col, num):
    if num < 1 or num > 9:
        return False

    if puzzle[row][col] != 0:
        return False

    # check row
    for i in range(9):
        if puzzle[row][i] == num:
            return False

    # check col
    for i in range(9):
        if puzzle[i][col] == num:
            return False

    # check 3x3
    start_row = row - (row % 3)
    start_col = col - (col % 3)
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
           if puzzle[i][j] == num:
                return False
    return True

#### Used with DFS without MRV heuristic ####
# def find_empty_cell(puzzle):
#     for row in range(9):
#         for col in range(9):
#             if puzzle[row][col] == 0:
#                 return (row, col)
#     return None

# get the domain for cell(row)(col)
def get_cell_domain(puzzle, row, col):
    valid_nums = []

    for num in range(1, 10):
        if is_valid(puzzle, row, col, num):
            valid_nums.append(num)

    return valid_nums

# MRV heuristic: return the cell(row)(col) where the domain size is the smallest
def pick_next_cell(puzzle):
    most_constrained_cell = None
    smallest_domain_size = 10
 
    for row in range(9):
        for col in range(9):
            if puzzle[row][col] == 0:
                current_domain = len(get_cell_domain(puzzle, row, col))
                if current_domain < smallest_domain_size:
                    smallest_domain_size = current_domain
                    most_constrained_cell = (row, col)
    return most_constrained_cell

#### DFS without MRV heuristic ####
# def solve_puzzle(puzzle):
#     empty_cell = find_empty_cell(puzzle)
# 
#     if empty_cell is None:
#         print("No more empty cells detected. Final board:")
#         build_sudoku_board(puzzle)
#         return True
# 
#     row = empty_cell[0]
#     col = empty_cell[1]
# 
#     for num in range(1,10):
#         if is_valid(puzzle, row, col, num):
#             puzzle[row][col] = num
#             if solve_puzzle(puzzle):
#                 return True
#             else:
#                 puzzle[row][col] = 0
#     return False

def solve_puzzle(puzzle):
    next_cell = pick_next_cell(puzzle)

    if next_cell is None:
        print("*********************************************************")
        print("No more empty cells detected. Final board:")
        build_sudoku_board(puzzle)
        return True

    row = next_cell[0]
    col = next_cell[1]

    for num in get_cell_domain(puzzle, row, col):
        print("\033[H", end="")
        puzzle[row][col] = num
        print("*********************************************************")
        print(f"Assigning {num} to the cell: ({row}, {col})\033[K")
        build_sudoku_board(puzzle)
        time.sleep(0.4)
        if solve_puzzle(puzzle):
            return True
        else:
            print("\033[H", end="")
            puzzle[row][col] = 0
            print("*********************************************************")
            print(f"[Backtracking] Removing {num} from the cell: ({row}, {col})\033[K")
            build_sudoku_board(puzzle)
            time.sleep(0.4)
    return False

def main():
    print("Initial State:")
    puzzle = [
        [0,0,0,0,0,2,7,0,8],
        [6,7,0,1,0,5,2,0,9],
        [0,0,0,3,0,0,0,0,0],
        [0,5,9,0,0,7,0,0,0],
        [3,0,1,6,0,9,0,0,7],
        [0,6,0,0,3,0,8,0,0],
        [0,0,4,7,5,3,9,0,6],
        [9,3,0,0,1,0,0,7,0],
        [5,0,0,0,9,6,0,0,0]
    ]

    build_sudoku_board(puzzle)

    solve_puzzle(puzzle)

    return 0

if __name__ == '__main__':
    main()