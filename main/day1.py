import os, sys

from config import INPUT_FOLDER, INPUT_FILE_DAY1
from helpers import *

"""
Day 1
Puzzle 1: Given a list of string integers, find the three most common numbers and multiply them.
Puzzle 2: Same as the puzzle 1 but with the three less common numbers in the list.
"""
@timer
@print_results
def main() -> tuple[int, int]:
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


if __name__ == "__main__":
    main()