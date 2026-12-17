import os, sys

from config import INPUT_FOLDER, INPUT_FILE_DAY6
from helpers import *

"""
Day 6: The input is a partial representation of a square shape graph where each node is a light. Each node has always between 2 and 4 neighbors because the edges are always left, right, top and bottom, not diagonal.
Puzzle 1: Locate the node in the middle of the graph.
Puzzle 2: 
"""
@timer
@print_results
def main() -> tuple[int, int]:
    nodes: dict[str, set[str]] = {}
    grid: list[list[str]] = []
    
    # Reading input file
    # Building a complete representation of the graph in a dict, guessing all the connections based on reverse finding of nodes and its neighbors
    try:
        input_path: str = os.path.join(INPUT_FOLDER, INPUT_FILE_DAY6)
        with open(input_path) as f: 
            for item in f:
                node, neighbors  = item.strip().split("-")
                if node not in nodes:
                    nodes[node] = set()
                for n in neighbors.split(","):
                    if n not in nodes:
                        nodes[n] = set()
                    nodes[n].add(node)
                    nodes[node].add(n)
                        
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        sys.exit(f"Error reading input file: {e}")
    
    starting_node: str
    located_nodes: set[str] = set()
    first_row: list[str] = []
    
    # Locating first corner
    for node in nodes:
        if len(nodes[node]) == 2:
            starting_node = node
            break
    
    # Locating nodes of first row
    first_row.append(starting_node)
    located_nodes.add(starting_node)
    previous_node: str = starting_node
    row_completed: bool = False
    
    while not row_completed:
        for node in nodes:
            if node in located_nodes:
                continue
            if len(nodes[node]) <= 3 and previous_node in nodes[node]:
                first_row.append(node)
                located_nodes.add(node)
                previous_node = node
                if len(nodes[node]) == 2:
                    row_completed= True
                    break
                
    grid.append(first_row)
    
    # Building next rows
    new_row: list[str]
    previous_row_i: int = 0
    
    while len(grid) < len(grid[0]):
        new_row = []
        
        for col_i in range(len(grid[0])):
            for node in nodes:
                if node in located_nodes:
                    continue
                if grid[previous_row_i][col_i] in nodes[node]:
                    new_row.append(node)
                    located_nodes.add(node)
        grid.append(new_row)
        previous_row_i += 1
    
    # Having built the entire grid, the node in the middle column of the middle row is the middle node of the grid
    middle_node: str = grid[len(grid) // 2][len(grid) // 2]
    
    
    
    for i, row in enumerate(grid):
        for j, node in enumerate(row):
            if node == "2026":
                print(f"{node}: {i} {j}")
            if node == "1":
                print(f"{node}: {i} {j}")
            if node == "2":
                print(f"{node}: {i} {j}")
            if node == "3":
                print(f"{node}: {i} {j}")
                                
        
    return middle_node, 0


if __name__ == "__main__":
    main()