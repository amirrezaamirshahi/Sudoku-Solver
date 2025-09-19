# Sudoku Solver: MRV and LCV Heuristic-Based Backtracking

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)

This project implements a **Sudoku Solver** using backtracking with **Minimum Remaining Values (MRV)** and **Least Constraining Value (LCV)** heuristics to efficiently solve 9x9 Sudoku puzzles. The solver supports multiple input methods: reading from a file, manual input, or generating random puzzles. Three variants are provided: basic MRV, MRV with degree heuristic, and MRV with LCV heuristic, optimizing the search for faster solutions.

The system is designed for puzzle enthusiasts, algorithm researchers, or students exploring constraint satisfaction problems (CSPs) and heuristic-based search techniques.

## 🎯 Project Overview

This project solves standard 9x9 Sudoku puzzles using backtracking with advanced heuristics:
- **MRV (Minimum Remaining Values)**: Selects the empty cell with the fewest valid values to minimize branching.
- **Degree Heuristic**: Breaks ties in MRV by choosing the cell with the most empty neighbors (in `MRV_Degree.py`).
- **LCV (Least Constraining Value)**: Prioritizes values that impose the fewest constraints on other cells (in `MRV_LCV.py`).
- **Input Flexibility**: Supports file-based input (`sudoku.txt`), manual input, or random puzzle generation.
- **Validation**: Ensures solutions adhere to Sudoku rules (rows, columns, 3x3 subgrids).

Key features:
- Efficient backtracking with heuristic optimization.
- Random puzzle generation with controlled clue density.
- Clean console output for original and solved boards.
- Modular design for easy extension or comparison of heuristics.

The solvers were tested on standard puzzles, including a sample from `sudoku.txt`, achieving solutions in milliseconds for typical cases.

## 🚀 Features

- **Solvers**: Three implementations:
  - `MRV.py`: Basic MRV heuristic.
  - `MRV_Degree.py`: MRV with degree heuristic for tie-breaking.
  - `MRV_LCV.py`: MRV with LCV heuristic for value ordering.
- **Input Methods**: File input, manual entry, or random generation (~17-30 clues).
- **Validation**: Strict checks for row, column, and 3x3 subgrid constraints.
- **Output**: Clear display of original and solved Sudoku boards.

| Feature | Description | Supported |
|---------|-------------|-----------|
| Heuristics | MRV, Degree, LCV | ✅ |
| Input | File, Manual, Random | ✅ |
| Board Size | Standard 9x9 Sudoku | ✅ |
| Validation | Row, Column, 3x3 Subgrid | ✅ |
| Output | Console-based board display | ✅ |

## 📋 Prerequisites

- Python 3.8 or higher
- No external dependencies (standard library only, including `random`)

### Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/sudoku-solver.git
   cd sudoku-solver
   ```

2. No additional dependencies are required, as the project uses only the Python standard library.

3. Prepare input file (optional):
   - Place a `sudoku.txt` file in the project root with a 9x9 grid (space-separated numbers, 0 for empty cells).
   - Example format (provided in `sudoku.txt`):
     ```
     5 3 0 0 7 0 0 0 0
     6 0 0 1 9 5 0 0 0
     0 9 8 0 0 0 0 6 0
     8 0 0 0 6 0 0 0 3
     4 0 0 8 0 3 0 0 1
     7 0 0 0 2 0 0 0 6
     0 6 0 0 0 0 2 8 0
     0 0 0 4 1 9 0 0 5
     0 0 0 0 8 0 0 7 9
     ```

## 🗂️ Project Structure

```
sudoku-solver/
├── MRV.py                # Basic MRV-based solver
├── MRV_Degree.py         # MRV with degree heuristic
├── MRV_LCV.py            # MRV with LCV heuristic
├── sudoku.txt            # Sample input puzzle
├── requirements.txt      # Empty (no external dependencies)
├── README.md             # This file!
└── LICENSE               # MIT License
```

## 🔧 Usage

### 1. Run a Solver
Execute one of the solver scripts:
```bash
python MRV.py
# or
python MRV_Degree.py
# or
python MRV_LCV.py
```

### 2. Menu Options
The interactive menu offers:
- **1. Read from file**: Loads `sudoku.txt`.
- **2. Manual input**: Enter a 9x9 grid row by row (space-separated, 0 for empty).
- **3. Random puzzle**: Generates a puzzle with ~17-30 clues.
- **4. Exit**: Closes the program.

Example:
```
Sudoku Solver Menu:
1. Read Sudoku from file
2. Input Sudoku manually
3. Generate a random Sudoku
4. Exit
Enter your choice (1-4): 1
Original Sudoku board:
5 3 0 0 7 0 0 0 0
6 0 0 1 9 5 0 0 0
...
Solved Sudoku board:
5 3 4 6 7 8 9 1 2
6 7 2 1 9 5 3 4 8
...
```

### 3. Customize Puzzles
- **File Input**: Edit `sudoku.txt` with your puzzle.
- **Manual Input**: Enter rows manually in the console.
- **Random Generation**: Modify `generate_random_sudoku()` in the scripts to adjust clue density (default ~17 clues).

### 4. Output
- **Console**: Displays the original and solved boards.
- If no solution exists, it reports "No solution exists for the provided Sudoku board."

## 📈 Results & Performance

- **Efficiency**: Solves standard 9x9 puzzles in milliseconds, with MRV_LCV typically fastest due to value ordering.
- **Accuracy**: Guaranteed valid solutions (or no solution if unsolvable).
- **Comparison**:
  - `MRV.py`: Simple and effective for easy puzzles.
  - `MRV_Degree.py`: Better for complex puzzles with many tied MRV cells.
  - `MRV_LCV.py`: Optimizes value selection, reducing backtracking steps.

Challenges:
- Random puzzle generation may occasionally produce unsolvable boards (tuned to ~17-30 clues for solvability).
- Hard puzzles with few clues may require more backtracking.

## 🤝 Contributing

Contributions welcome! Fork the repo, create a feature branch, and submit a PR. Focus areas:
- Add visualization (e.g., PyGame or Tkinter GUI).
- Implement forward checking or arc consistency for faster solving.
- Enhance random puzzle generation to ensure solvability.
- Add performance benchmarking for different heuristics.

## 📞 Authors & Acknowledgments

- **Primary Developer**: [Amirreza Amirshahi] – [amirreza2002amirshahi@gmail.com](mailto:amirreza2002amirshahi@gmail.com)
- Thanks to the Python community for robust standard libraries.
- Inspired by classic Sudoku puzzles and CSP algorithms.



*Last Updated: September 19, 2025*  
*Stars: ⭐ Help us reach 100!*