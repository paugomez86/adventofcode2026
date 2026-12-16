import os, sys

from config import INPUT_FOLDER, INPUT_FILE_DAY2
from helpers import *

"""
Day 2
Puzzle 1: A robot has to complete a route going from one checkpoint to another. Each checkpoint is represented by a letter. The robot always repeats the same pattern of checkpoints and
    from one checkpoint to the following there's always a distance of 1 and it can't go backwards. The input given is the complete route. Having into account that to go from one checkpoint
    to another, the robot may have to go through other checkpoints in between, the algorythm should calculate the length of the whole given route. It always starts in checkpoint "r".
    Note: To go from one checkpoint to the same, it has to go through the whole checkpoint pattern.
Puzzle 2: Rearrange the original input route so the robot has to follow the longest distance possible.
"""
@timer
@print_results
def main() -> tuple[int, int]:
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
    
    ### Puzzle 1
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
    
    ### Puzzle 2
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

if __name__ == "__main__":
    main()