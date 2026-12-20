# part 1
grid = dict(set())
with open("input.txt", encoding = "utf-8") as f:
    for line in f:
        line = line.strip("\n")
        node = line.split("-")[0]
        neighbors = line.split("-")[1]
        neighbors = neighbors.split(",")
        grid.setdefault(node, set()).update(neighbors)
 
        for neigh in neighbors:
            grid.setdefault(neigh, set()).add(node)

corners = []
for key, value in grid.items():
    if len(value) == 2:
        corners.append(key)

def bfs(grid, node):
    nodes = []
    visited = set()
    to_visit = [(node, 0)]
    
    while to_visit:
        current, dist = to_visit.pop(0)
        if current in visited:
            continue

        nodes.append((current, dist))
        visited.add(current)

        neighbors = grid[current]
        for neigh in neighbors:
            to_visit.append((neigh, dist + 1))

    return nodes

center_nodes = set()
for corner in corners:
    nodes = bfs(grid, corner)
    middle_distance = nodes[len(grid)//2][1]
    potential_center_nodes = []

    for node, distance in nodes:
        if distance == middle_distance:
            potential_center_nodes.append(node)

    if len(center_nodes) == 0:
        center_nodes = set(potential_center_nodes)
    else:
        center_nodes = center_nodes & set(potential_center_nodes)
    if len(center_nodes) == 1:
        break

center_node = next(iter(center_nodes))
print(f"Part one: {center_node}") 

# part 2
import math
import sys
from collections import deque
from fractions import Fraction

INPUT = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

# The three lights with known positions, and the light we want to find
ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
TARGET = "2026"

# --- Read the graph: each line is "node-neighbor,neighbor,..." ---
grid = {}
with open(INPUT, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        node, rest = line.split("-")
        neighbors = rest.split(",")
        grid.setdefault(node, set()).update(neighbors)
        for neigh in neighbors:
            grid.setdefault(neigh, set()).add(node)


def bfs(grid, start):
    """Number of steps from start to every node."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neigh in grid[current]:
            if neigh not in dist:
                dist[neigh] = dist[current] + 1
                queue.append(neigh)
    return dist


# --- Step 1: local (row, col) coordinates from the graph alone ---
side = math.isqrt(len(grid)) - 1          # steps along one edge
assert (side + 1) ** 2 == len(grid), "grid is not square"

corners = [node for node, neigh in grid.items() if len(neigh) == 2]
corner_1 = corners[0]
dist_1 = bfs(grid, corner_1)

# A corner on the same edge is exactly `side` steps away (the opposite one is 2*side)
corner_2 = next(c for c in corners if dist_1[c] == side)
dist_2 = bfs(grid, corner_2)

# dist_1 = r + c and dist_2 = r + (side - c)  ->  solve for r and c
local = {}
for node in grid:
    a, b = dist_1[node], dist_2[node]
    c = (a - b + side) // 2
    r = a - c
    local[node] = (r, c)

# --- Step 2: solve world = P1 + (r - r1)*U + (c - c1)*V from the anchors ---
r1, c1 = local["1"]
a2, b2 = local["2"][0] - r1, local["2"][1] - c1
a3, b3 = local["3"][0] - r1, local["3"][1] - c1
det = a2 * b3 - b2 * a3
assert det != 0, "anchors lie on one line in the grid"

P1 = ANCHORS["1"]
U, V = [], []
for k in (0, 1):                           # x, then y
    e2 = ANCHORS["2"][k] - P1[k]
    e3 = ANCHORS["3"][k] - P1[k]
    U.append(Fraction(e2 * b3 - b2 * e3, det))
    V.append(Fraction(a2 * e3 - e2 * a3, det))

# Sanity checks: grid steps must be equal length and at right angles
assert U[0] ** 2 + U[1] ** 2 == V[0] ** 2 + V[1] ** 2, "U and V differ in length"
assert U[0] * V[0] + U[1] * V[1] == 0, "U and V are not perpendicular"


def world(node):
    r, c = local[node]
    return tuple(P1[k] + (r - r1) * U[k] + (c - c1) * V[k] for k in (0, 1))


for name, pos in ANCHORS.items():
    assert world(name) == pos, f"anchor {name} does not land on {pos}"

# --- Step 3: the answer ---
x, y = world(TARGET)
print(f"Part two: {x},{y}")
