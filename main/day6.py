import os, sys

from config import INPUT_FOLDER, INPUT_FILE_DAY6
from helpers import *

"""
Day 6: 
Puzzle 1: 
Puzzle 2: 
"""
@timer
@print_results
def main() -> tuple[int, int]:
    input_dict: dict[int, list[int]] = {}
    
    # Reading input file
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY6)
        with open(input_path) as f: 
            for item in f:
                split = item.split("-")
                input_dict[int(split[0])] = [int(n.rstrip("\n")) for n in split[1].split(",")]
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    complete_dict: dict[int, list[int]] = input_dict.copy()
    
    for k, v in input_dict.items():
        for item in v:
            if item not in input_dict:
                complete_dict[item] = []
            if k not in complete_dict[item]:
                complete_dict[item].append(k)
    
    most_edges_node: int = None
    
    for k, v in complete_dict.items():
        print(f"{k}: {v}")
    
    
    
    
        
    return 0, 0


if __name__ == "__main__":
    main()