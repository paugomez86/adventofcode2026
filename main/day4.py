import os, sys

from itertools import batched

from config import INPUT_FOLDER, INPUT_FILE_DAY4
from helpers import *

"""
Day 4
Puzzle 1: The input is a series of strings of colors represented with one letter and interrogation signs. Those are wildcards. The puzzle consists of guessing an instruction in the form of a substring of one-letter colors that, once concatenated
    as many times as needed to cover (or surpass) the length of the input string, the colors match ignoring the wildcard interrogation characters. For example, to solve "r??g?", the instruction could be "rg" because it becomes "rgrgrg" which matches
    the given input. The algorythm has to guess the shortest number of instructions needed to solve the whole input list. The colors needed are not important.
Puzzle 2: Same as puzzle 1 but instead of a list of strings, the whole input has to be treated as one long string.
"""
@timer
@print_results
def main() -> tuple[int, int]:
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
        with open(input_path) as f:
            barcodes: list[str] = [s for s in f.read().split("\n")]
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    ### Puzzle 1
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