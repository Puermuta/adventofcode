# part 2
from pprint import pprint
from copy import deepcopy
from math import prod
import heapq

DIRECTIONS = ((0, -1), (0, 1), (-1, 0), (1, 0))

regions = []
with open("input.txt", encoding = "utf-8") as f:
    current = []
    for line in f:
        line = line.strip("\n")
        if line == "":
            regions.append(current)
            current = []
        else:
            current.append(list(line))
    regions.append(current)

# find robots and shelters
robots = []
shelters = []
for region in regions:
    current_robots = []
    current_shelters = []
    for y, row in enumerate(region):
        for x, item in enumerate(row):
            if item == "@":
                current_robots.append((x, y))
            if item == "S":
                current_shelters.append((x, y))
    robots.append(current_robots)
    shelters.append(current_shelters)

def shelter_mapping(grid, shelters): # We assume that each robot wants to reach the shelter in its column.
    mapped_grid = deepcopy(grid)
    
    to_visit = [shelter + (0,) for shelter in shelters]
    visited = set()
    while to_visit:
        x, y, distance = to_visit.pop(0)
        
        if (x, y) in visited:
            continue

        visited.add((x, y))
        mapped_grid[y][x] = distance

        for dy, dx in DIRECTIONS:
            if mapped_grid[y + dy][x + dx] == "." or mapped_grid[y + dy][x + dx] == "@":
                to_visit.append((x + dx, y + dy, distance + 1))

    return mapped_grid

def broadcast(grid, robots, mapped_grid):
    seen = set() # (combination_set)
    combinations = [tuple([9999, 0] + robots)]

    shelter = False
    while combinations:
        _, iteration, *combination = heapq.heappop(combinations) # We dont need the heuristic, it is just for sorting.

        if tuple(combination) in seen:
            continue

        seen.add(tuple(combination))
        
        shelter = True
        for dy, dx in DIRECTIONS:
            new_combination = []
            heuristic = 0

            for x, y in combination:
                shelter &= grid[y][x] == "S"
                
                if grid[y + dy][x + dx] != "#": 
                    heuristic = max(mapped_grid[y + dy][x + dx] + iteration, heuristic)
                    new_combination.append((x + dx, y + dy))
                else:
                    heuristic = max(mapped_grid[y][x] + iteration, heuristic)
                    new_combination.append((x, y))
            
            heapq.heappush(combinations, tuple([heuristic, iteration + 1] + new_combination))

            if shelter:
                return iteration

    return -1
    
"""
for region in regions:
    for row in region:
        for item in row:
            print(item, end="")
        print()
    print()
"""
res = 1
for n, region in enumerate(regions):
    curr_robots = robots[n]
    mapped_grid = shelter_mapping(region, shelters[n])
    res *= broadcast(region, curr_robots, mapped_grid)

print(f"Part two: {res}")


