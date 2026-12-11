from collections.abc import Callable
from math import ceil
from itertools import batched
import sys, os

from config import *

def main():
    day4()

def print_results(func):
    def wrapper():
        solution: tuple[int, int] = func()
        
        print(f"Solution to puzzle 1: {solution[0]}")
        print(f"Solution to puzzle 2: {solution[1]}")

    return wrapper


"""
Day 1
Puzzle 1: Given a list of string integers, find the three most common numbers and multiply them.
Puzzle 2: Same as the puzzle 1 but with the three less common numbers in the list.
"""
@print_results
def day1() -> tuple[int, int]:
    numbers_dict: dict[int, int] = {}
    
    # Reading input file
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY1)
        with open(input_path) as f: 
            for num in f:
                num = int(num.strip())
                if num not in numbers_dict:
                    numbers_dict[num] = 1
                else:
                    numbers_dict[num] += 1
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    # Transforming dict to list
    numbers_list: list[tuple[int, int]] = []
    
    for k, v in numbers_dict.items():
        numbers_list.append((k, v))

    # Sorting list by tuple's index 1 asc and desc to identify the 3 most and least common numbers and multiply them
    most_common_multiplied: int = 1
    least_common_multiplied: int = 1
    
    numbers_list = sorted(numbers_list, key=lambda x: x[1], reverse=True)   
    for item in numbers_list[:3]:
        most_common_multiplied = most_common_multiplied * item[0]
    
    numbers_list = sorted(numbers_list, key=lambda x: x[1], reverse=False)
    for item in numbers_list[:3]:
        least_common_multiplied = least_common_multiplied * item[0]
    
    return most_common_multiplied, least_common_multiplied


"""
Day 2
Puzzle 1: A robot has to complete a route going from one checkpoint to another. Each checkpoint is represented by a letter. The robot always repeats the same pattern of checkpoints and
    from one checkpoint to the following there's always a distance of 1 and it can't go backwards. The input given is the complete route. Having into account that to go from one checkpoint
    to another, the robot may have to go through other checkpoints in between, the algorythm should calculate the length of the whole given route. It always starts in checkpoint "r".
    Note: To go from one checkpoint to the same, it has to go through the whole checkpoint pattern.
Puzzle 2: Rearrange the original input route so the robot has to follow the longest distance possible.
"""
@print_results
def day2() -> tuple[int, int]:
    original_route: str
    
    # Reading input file
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY2)
        with open(input_path) as f: 
            original_route = f.read().strip()
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    pattern: str = "roygbv"
    origin: str = "r"
    
    checkpoint_from: str = origin
    checkpoint_to: str
    step_distance: int
    original_total_distance: int = 0
    
    longest_pattern: str = f'{origin}' + ''.join([c for c in pattern[::-1] if c is not origin])
    checkpoint_count: dict[str, int] = {}
    rearranged_route: str = ""
    longest_total_distance: int = 0
    
    # Cycling the original route to count checkpoints and calculate the total distance.
    for checkpoint in original_route:
        # Adding checkpoint count to checkpoint_count.
        if checkpoint not in checkpoint_count:
            checkpoint_count[checkpoint] = 1
        else:
            checkpoint_count[checkpoint] += 1
        
        checkpoint_to = checkpoint
        step_distance = pattern.index(checkpoint_to) - pattern.index(checkpoint_from)
        if step_distance <= 0:
            step_distance += len(pattern)
        original_total_distance += step_distance
        checkpoint_from = checkpoint_to
    
    # Building the rearranged route using values in checkpoint_count.
    for checkpoint in longest_pattern:
        if checkpoint in checkpoint_count:
            rearranged_route += checkpoint_count[checkpoint] * checkpoint
    
    # Calculating length of rearranged route starting from origin "r".
    checkpoint_from = origin
    
    for checkpoint in rearranged_route:
        checkpoint_to = checkpoint
        step_distance = pattern.index(checkpoint_to) - pattern.index(checkpoint_from)
        if step_distance <= 0:
            step_distance += len(pattern)
        longest_total_distance += step_distance
        checkpoint_from = checkpoint_to
    
    return original_total_distance, longest_total_distance


"""
Day 3
Puzzle 1: The input is a grid of '#' and '.' characters representing trees and ground. The algorythm has to count the total sqares of equal height and width formed by trees on the edges.
    Squares must be grid-aligned and multiple squares may overlap in any possible way.
Puzzle 2: Same as puzzle 1 but sqares may be rotated. They are not longer required to be grid-aligned.
"""
@print_results
def day3() -> tuple[int, int]:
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
                # Looking for grid-aligned sqares.
                side_length = 0
                for side_horizontal_i in range(col + 1, len(grid[row])):
                    side_length += 1
                    if row + side_length >= len(grid):
                        break
                    if grid[row][side_horizontal_i] == "#" and grid[row + side_length][col] == "#" and grid[row + side_length][side_horizontal_i] == "#":
                        total_aligned_sqares += 1
                        total_squares += 1
                # Looking for rotated sqares.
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


"""
Day 3
Puzzle 1: The input is a series of strings of colors represented with one letter and interrogation signs. Those are wildcards. The puzzle consists of guessing an instruction in the form of a substring of one-letter colors that, once concatenated
    as many times as needed to cover (or surpass) the length of the input string, the colors match ignoring the wildcard interrogation characters. For example, to solve "r??g?", the instruction could be "rg" because it becomes "rgrgrg" which matches
    the given input. The algorythm has to guess the shortest number of instructions needed to solve the whole input list. The colors needed are not important.
Puzzle 2: Same as puzzle 1 but instead of a list of strings, the whole input has to be treated as one long string.
"""
@print_results
def day4() -> tuple[int, int]:
    def is_valid_instruction_length(barcode: list[str], instruction_length: int) -> bool:
        instruction_set: list[str] = ["?"] * instruction_length
        for batch in batched(barcode, instruction_length):
            for i, (a, b) in enumerate(zip(batch, instruction_set)):
                if a == "?" or a == b:
                    continue
                if b == "?" and a != "?":
                    instruction_set[i] = a
                    continue
                if a != b:
                    return False
        return True
    
    barcodes: list[str] = []
    
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY4)
        """ input_path = "inputs/test" """
        with open(input_path) as f:
            barcodes = [s for s in f.read().split("\n")]
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    total_instructions: int = 0
    
    for barcode in barcodes:
        for instruction_length in range(1, len(barcode) + 1):
            if is_valid_instruction_length(barcode, instruction_length):
                total_instructions += instruction_length
                break
   
                
    ### Puzzle 2
    
    long_barcode: str = "".join(barcodes)
    long_total_instructions: int = 0
    
    for instruction_length in range(1, len(long_barcode) + 1):
        if is_valid_instruction_length(long_barcode, instruction_length):
            long_total_instructions += instruction_length
            break
      
    return total_instructions, long_total_instructions


if __name__ == "__main__":
    main()
