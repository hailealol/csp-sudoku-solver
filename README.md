# Sudoku Solver
Sudoku solver modeled as a CSP. Built in Python using recursive backtracking and an MRV heuristic with terminal visualization. This project was developed for CSC 480: AI Foundations during the Fall 2026 semester.

## Project Overview
The objective of this project is to solve a partially completed 9x9 Sudoku puzzle without violating the rules of Sudoku (aka satisfy the constraints). The program also provides visualization of the board states in the terminal to allow the user to observe how the puzzle is being searched through, such as variable assignments, remaining domain, dead ends, and backtracking.

## Demo
<img src="sudokuSolver.gif" alt="Sudoku Solver Demo" width="412">

## Program Structure
| Function              | Description                                                        |
| --------------------- | ------------------------------------------------------------------ |
| build_sudoku_board()  | Formats and displays the sudoku grid                               |
| is_valid()            | Determines whether an assignment satisfies the sudoku constraints  |
| get_cell_domain()     | Calculates the remaining legal values for a cell                   |
| pick_next_cell()      | Selects the most constrained unassigned cell using MRV             |
| solve_puzzle()        | Performs a recursive search and backtracking                       |
| main()                | Initializes the puzzle and executes the solver                     |

## Tech
<ul>
  <li>Python</li>
  <li>Python Standard Library</li>
  <li>ANSI escape sequences</li>
  <li>Git and GitHub</li>
</ul>

## Getting Started
### Requirements
<ul>
  <li>Python 3</li>
  <li>A terminal that supports ANSI escape sequences</li>
</ul>

### Running the Program
To run this project, clone the repository:

```bash
git clone https://github.com/hailealol/csp-sudoku-solver.git
```

Open the project in an IDE and run the code / navigate to the project directory and run the following command:

```bash
python main.py
```
