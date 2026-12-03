from collections.abc import Callable
import sys

def main():
    day2()

def print_result(func):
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
@print_result
def day1() -> tuple[int, int]:
    numbers_dict: dict[int, int] = {}
    numbers_list: list[tuple[int, int]] = []
    
    try:
        with open("./inputs/day1") as f: 
            for num in f:
                num = int(num.strip())
                if num not in numbers_dict:
                    numbers_dict[num] = 1
                else:
                    numbers_dict[num] += 1
    except FileNotFoundError as e:
        sys.exit(e)
    
    for k, v in numbers_dict.items():
        numbers_list.append((k, v))

    
    result1: int = 1
    result2: int = 1
    
    numbers_list = sorted(numbers_list, key=lambda x: x[1], reverse=True)   
    for item in numbers_list[:3]:
        result1 = result1 * item[0]
    
    numbers_list = sorted(numbers_list, key=lambda x: x[1], reverse=False)
    for item in numbers_list[:3]:
        result2 = result2 * item[0]
    
    return result1, result2


"""
Day 2
Puzzle 1: A robot has to complete a route going from one checkpoint to another. Each checkpoint is represented by a letter. The robot always repeats the same pattern of checkpoints.
    The input given is the complete route. Having into account that to go from one checkpoint to another, the robot may have to go through other checkpoints in between, calculate
    the length of the whole given route.
"""
@print_result
def day2() -> tuple[int, int]:
    pattern: str = "roygbv"
    route: str
    
    try:
        with open("./inputs/day2") as f: 
            route = f.read().strip()
    except FileNotFoundError as e:
        sys.exit(e)
    
    origin: str = "r"
    destination: str
    step_distance: int
    total_distance: int = 0
    
    for checkpoint in route:
        destination = checkpoint
        step_distance = pattern.index(destination) - pattern.index(origin)
        if step_distance <= 0:
            step_distance += len(pattern)
        total_distance += step_distance
        origin = destination
        
    print(total_distance)
    return "", ""


if __name__ == "__main__":
    main()
