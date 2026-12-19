import os, sys

from config import INPUT_FOLDER, INPUT_FILE_DAY7
from helpers import *

"""
Day 7: 
Puzzle 1: 
Puzzle 2: 
"""

@timer
@print_results
def main() -> tuple[str, str]:
    locations: dict[str, list[str | tuple[int, int]] | tuple[int,int]] = {}
    
    # Reading input file
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY7)
        input_path = "input/test"
        with open(input_path) as f: 
            for item in f:
                location, *instructions = item.split()
                if "at" in instructions:
                    coords: tuple[int, int] = tuple(instructions[2].split(","))
                    locations[location] = coords
                elif "between" in instructions:
                    locations[location] = [e for e in instructions if e != "is" and e != "and"]
                elif "from" in instructions:
                    
                    locations[location] = [e for e in instructions if e != "is" and "," not in e]
                    locations[location].insert(0, convert_distance(instructions[1]))
                        
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    
    
    print_locations(locations)
    
    print()
    return "", ""

def convert_distance(s: str) -> tuple[int, int]:
    split = s.split(",")
    return int(split[0]), int(split[1])

def find_location(location: str | tuple[int, int]) -> tuple[int, int]:
    
    return 0, 0

def is_coords(location: str | tuple[int, int]) -> bool:
    
    return False

def print_locations(locations):
    for item in locations:
        print(f"{item}: {locations[item]}")

if __name__ == "__main__":
    main()