import os, sys

from config import INPUT_FOLDER, INPUT_FILE_DAY3
from helpers import *

"""
Day 3
Puzzle 1: The input is a grid of '#' and '.' characters representing trees and ground. The algorythm has to count the total sqares of equal height and width formed by trees on the edges.
    Squares must be grid-aligned and multiple squares may overlap in any possible way.
Puzzle 2: Same as puzzle 1 but sqares may be rotated. They are not longer required to be grid-aligned.
"""
@timer
@print_results
def main() -> tuple[int, int]:
    grid: list[str] = []
    
    # Reading input file
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY3)
        with open(input_path) as f:
            grid = [s for s in f.read().split("\n")]
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    total_aligned_sqares: int = 0
    total_squares: int = 0
    side_length: int
    
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == "#":
                ### Looking for grid-aligned sqares. Puzzle 1
                side_length = 0
                for side_horizontal_i in range(col + 1, len(grid[row])):
                    side_length += 1
                    if row + side_length >= len(grid):
                        break
                    if grid[row][side_horizontal_i] == "#" and grid[row + side_length][col] == "#" and grid[row + side_length][side_horizontal_i] == "#":
                        total_aligned_sqares += 1
                        total_squares += 1
                ### Looking for rotated sqares. Puzzle 2
                side_v_offset = 0
                for side_diagonal_row_i in range(row + 1, len(grid)):
                    side_h_offset = 0
                    side_v_offset += 1
                    for side_diagonal_col_i in range(col + 1, len(grid[row])):
                        side_h_offset += 1
                        if grid[row + side_v_offset][col + side_h_offset] == "#":
                            target_row: int = row + side_h_offset
                            target_col: int = col + side_v_offset * -1
                            if target_row >= len(grid) or target_col < 0:
                                continue
                            if grid[target_row][target_col] == "#":
                                target_row = target_row + side_v_offset
                                target_col = target_col + side_h_offset
                                if target_row >= len(grid) or target_col >= len(grid[row]):
                                    continue
                                if grid[target_row][target_col] == "#":
                                    total_squares += 1
            
    return total_aligned_sqares, total_squares


if __name__ == "__main__":
    main()