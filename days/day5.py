import os, re, sys

from config import *
from days.helpers import *
from itertools import product

"""
Day 5: A series of buttons that represent each one a mathmatical operation is given (append number, multiply by X, divide by X, replace number, turn to octal, and backspace a digit).
Puzzle 1: Assuming 0 is starting value, calculate the total sum of results that give a combination of at most 3 of the given buttons.
Puzzle 2: There is no max of 3 buttons combination to calculate the whole result that can be got, but no partial result may exceed 4 digits.
"""
@timer
@print_results
def day5() -> tuple[int, int]:
    def append(current: int, value: int) -> int:
        return int(str(current) + str(value))
    
    def multiply(current: int, times: int) -> int:
        return current * times
    
    def divide(current: int, by: int) -> int:
        return current // by
    
    def replace(current: int, from_num: int, to_num: int) -> int:
        return int(str(current).replace(str(from_num), str(to_num)))
    
    def oct(current: int) -> int:
        if current == 0:
            return 0
        
        remainders: list[int] = []
        
        while current != 0:
            remainders.append(str(current % 8))
            current = current // 8
        
        remainders.reverse()
        return int("".join(remainders))
    
    def bksp(current: int) -> int:
        if current < 10:
            return 0
        
        return int(str(current)[0:-1])
    
    def get_btn_combinations(buttons: list[str]) -> list[list[str]]:
        combinations: list[list[str]] = []
        
        for b in buttons:
            combinations.append((b,))
        
        for b in list(product(buttons, repeat=2)):
            combinations.append(b)
        
        for b in list(product(buttons, repeat=3)):
            combinations.append(b)
            
        return combinations
    
    def push_button(current_value: int, btn: str) -> int:
        if btn == "oct":
            current_value = oct(current_value) 
        elif btn == "bksp":
            current_value = bksp(current_value)
        elif re.search(r"^\d+$", btn): # Append. Example: "6"
            current_value = append(current_value, int(btn))
        elif re.search(r"^\*{1}\d+$", btn): # Multiply. Example: "*6"
            current_value = multiply(current_value, int(btn.lstrip("*")))
        elif re.search(r"^\/{1}\d+$", btn): # Divide. Example: "/6"
            current_value = divide(current_value, int(btn.lstrip("/")))
        elif re.search(r"^\d+->\d+$", btn): # Replace. Example "4->6"
            btn_split: list[str] = btn.split("->")
            from_num: int = int(btn_split[0])
            to_num: int = int(btn_split[1])
            current_value = replace(current_value, from_num, to_num)
        
        return current_value
    
    # Reading input file
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY5)
        with open(input_path) as f: 
            input_buttons: list[str] = [b.strip("[]") for b in f.read().split()]
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    ### Puzzle 1
    partial_result_list: list[int] = []
    total_result_1: int = 0
    
    for btn_combination in get_btn_combinations(input_buttons):
        partial_result: int = 0
        
        for btn in btn_combination:
            partial_result = push_button(partial_result, btn)
            
        if partial_result in partial_result_list:
            continue
        
        total_result_1 += partial_result
        partial_result_list.append(partial_result)
    
    ### Puzzle 2
    total_result_2: int = total_result_1
    
    for result in partial_result_list:
        for btn in input_buttons:
            new_partial_result: int = push_button(result, btn)
            if new_partial_result > 9999 or new_partial_result in partial_result_list:
                continue
            partial_result_list.append(new_partial_result)
            total_result_2 += new_partial_result
    
    
    return total_result_1, total_result_2