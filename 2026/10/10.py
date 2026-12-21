# part 1
from pprint import pprint
from copy import deepcopy
from math import prod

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

# find robots
robots = []
for region in regions:
    current = []
    for y, row in enumerate(region):
        for x, item in enumerate(row):
            if item == "@":
                current.append((x, y))
    robots.append(current)

def bfs(grid, robots):
    sketch_grid = deepcopy(grid)

    seen = {robot: set() for robot in robots}
    to_search = [[tup + (0,)] for tup in robots]
    distances = [0 for _ in robots]

    while prod(distances) == 0:
        for n, robot in enumerate(robots):
            if to_search[n] == []:
                continue

            x, y, iteration = to_search[n].pop()
            
            if (x, y) in seen[robot] or sketch_grid[y][x] == iteration: # if the pos is already occupied :)
                continue

            if grid[y][x] == "S":
                distances[n] = iteration
                to_search[n] = []
                continue

            sketch_grid[y][x] = iteration
            seen[robot].add((x, y))
            
            if grid[y - 1][x] != "#":
                to_search[n].append((x, y - 1, iteration + 1))

            if grid[y + 1][x] != "#":
                to_search[n].append((x, y + 1, iteration + 1))

            if grid[y][x - 1] != "#":
                to_search[n].append((x - 1, y, iteration + 1))

            if grid[y][x + 1] != "#":
                to_search[n].append((x + 1, y, iteration + 1))
    
    return sum(distances)
    

for region in regions:
    for row in region:
        for item in row:
            print(item, end="")
        print()
    print()

res = 1
for n, region in enumerate(regions):
    curr_robots = robots[n]
    res *= bfs(region, curr_robots)

print(f"Part one: {res}")


