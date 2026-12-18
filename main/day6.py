import os, sys

from config import INPUT_FOLDER, INPUT_FILE_DAY6
from helpers import *

"""
Day 6: The input is a partial representation of a square-shaped graph. Each node has always between 2 and 4 neighbors because the edges are always left, right, top and bottom, not diagonal.
Puzzle 1: Locate the node in the middle of the graph.
Puzzle 2: Locate the node with ID 2026 taking into consideration that there is only one correct orientation for the grid. This orientation has to make nodes 1 to 3 coincide with the given target coordinates.
    There is also an amount in the coordinates.
"""

node1_target_coords: tuple[int, int] = (47,30)
node2_target_coords: tuple[int, int] = (29,59)
node3_target_coords: tuple[int, int] = (56,35)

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
    
    ### Puzzle 1
  
    # Finding corners
    corners: list[str] = []
    row_reverse: bool = False
    
    for node in nodes:
        if len(nodes[node]) == 2:
            corners.append(node)          

    # Building grids and checking orientation until correct is found
    grid_found: bool = False
    
    while(not grid_found):
        for corner in corners:
            grid = build_grid(nodes, corner, row_reverse)
            if is_correct_grid_orientation(grid):
                grid_found = True
                break
        if not row_reverse:
            row_reverse = True
        else:
            row_reverse = False
    
    # Having built the entire grid, the node in the middle column of the middle row is the middle node of the grid
    middle_node: str = grid[len(grid) // 2][len(grid) // 2]

    ### Puzzle 2
    
    # We already found the correctly oriented grid, now we must find the offset to get the target coordenates of node 2026
    grid_offset: tuple[int, int] = get_grid_offset(grid)
    node2026_coords = get_node_coords(grid, "2026")
    node2026_target_coords = apply_offset_to_node(node2026_coords, grid_offset)
    
    stringified_coords: str = f"{node2026_target_coords[0]},{node2026_target_coords[1]}"
    
    return middle_node, stringified_coords


def build_grid(nodes: dict[str, set[str]], first_corner: str, row_reverse: bool) -> list[list[str]]:
    # Locating nodes of first row
    grid: list[str[str]] = []
    located_nodes: set[str] = set()
    first_row: list[str] = []
    previous_node: str
    row_completed: bool = False
    
    first_row.append(first_corner)
    located_nodes.add(first_corner)
    
    if not row_reverse:
        next_node = list(nodes[first_corner])[0]
    else:
        next_node = list(nodes[first_corner])[1]
    
    first_row.append(next_node)
    located_nodes.add(next_node)
    previous_node = next_node
    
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
    
    return grid

def get_node_coords(grid: list[list[str]], node_id: str) -> tuple[int, int]:
    for row_i in range(len(grid)):
        for col_i in range(len(grid[row_i])):
            if grid[row_i][col_i] == node_id:
                return (col_i, row_i)
            
def calculate_distance(node1_coords: tuple[int, int], node2_coords: tuple[int, int]) -> tuple[int, int]:
    x_distance: int = node1_coords[0] - node2_coords[0]
    y_distance: int = node1_coords[1] - node2_coords[1]
    
    return x_distance, y_distance

def is_correct_grid_orientation(grid: list[list[str]]) -> bool:
    actual_node1_coords: str = get_node_coords(grid, "1")
    actual_node2_coords: str = get_node_coords(grid, "2")
    actual_node3_coords: str = get_node_coords(grid, "3")
    
    if calculate_distance(node1_target_coords, node2_target_coords) == calculate_distance(actual_node1_coords, actual_node2_coords):
        if calculate_distance(node2_target_coords, node3_target_coords) == calculate_distance(actual_node2_coords, actual_node3_coords):
            if calculate_distance(node3_target_coords, node1_target_coords) == calculate_distance(actual_node3_coords, actual_node1_coords):
                return True
    return False

def get_grid_offset(grid: list[list[str]]) -> tuple[int, int]:
    offset = calculate_distance(node1_target_coords, get_node_coords(grid, "1"))
    return offset

def apply_offset_to_node(node_coords: tuple[int, int], offset: tuple[int, int]) -> tuple[int, int]:
    return node_coords[0] + offset[0], node_coords[1] + offset[1]

def write_grid_to_file(grid: list[list[str]]):
    with open("grid.txt", "w") as f:
        for row in grid:
            for node in row:
                f.write(f"{node}".ljust(5))
            f.write("\n")

if __name__ == "__main__":
    main()