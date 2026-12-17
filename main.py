import time

# print out the puzzle in a 9x9 grid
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

# check whether a number satisfies the rules of sudoku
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

# return the domain for any given cell
def get_cell_domain(puzzle, row, col):
    valid_nums = []

    for num in range(1, 10):
        if is_valid(puzzle, row, col, num):
            valid_nums.append(num)

    return valid_nums

# use MRV heuristic to select an empty cell with the smallest domain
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

# solve sudoku puzzle using recursive depth-first search, backtracking, and mrv heuristic
def solve_puzzle(puzzle):
    next_cell = pick_next_cell(puzzle)

    if next_cell is None:
        # reposition terminal cursor to the top left corner to print the board states without continuous scrolling
        print("\033[H", end="")
        print("No more empty cells. Final board:")
        build_sudoku_board(puzzle)
        time.sleep(0.4)
        return True

    row = next_cell[0]
    col = next_cell[1]
    domain = get_cell_domain(puzzle, row, col)

    # visualize detected dead end before backtracking
    if len(domain) == 0:
        print("\033[H", end="")
        # display current state and clear leftover characters from the terminal with \033[K
        print(f"Dead end found at cell: ({row+1}, {col+1})\033[K")
        print(f"Domain: {domain}\033[K")
        build_sudoku_board(puzzle)
        time.sleep(0.8)

    for num in domain:
        puzzle[row][col] = num

        print("\033[H", end="")
        print(f"Assigning {num} to the cell: ({row+1}, {col+1})\033[K")
        print(f"Domain: {domain}\033[K")
        build_sudoku_board(puzzle)
        # change how fast the board states print while assigning numbers
        time.sleep(0.4)

        # exit function once the original call returns true & backtrack if false is returned
        if solve_puzzle(puzzle):
            return True
        else:
            puzzle[row][col] = 0
            print("\033[H", end="")
            print(f"[Backtracking] Removing {num} from the cell: ({row+1}, {col+1})\033[K")
            print(f"Domain: {domain}\033[K")
            build_sudoku_board(puzzle)
            # change how fast the board states print while backtracking
            time.sleep(0.4)
    return False

def main():
    # clear terminal to remove any output from previous executions and move cursor to top left
    print("\033[2J\033[H", end="")
    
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

    print("Initial State:")
    build_sudoku_board(puzzle)
    time.sleep(0.8)

    solve_puzzle(puzzle)

    return 0

if __name__ == '__main__':
    main()