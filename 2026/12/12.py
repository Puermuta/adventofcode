import heapq
from collections import deque

expansions = 8 # how many times the recursive rooms are expanded

with open("input.txt", encoding = "utf-8") as f:
    text = f.read()

# parse every room into its recursive grid (names) and its mundane grid (walls)
room_names = {}
room_walls = {}
for part in text.split('Room "')[1:]:
    name = part[0]
    body = part.split(":", 1)[1].strip()
    two_grids = body.split("\n\n")
    room_names[name] = two_grids[0].split("\n")
    room_walls[name] = two_grids[1].split("\n")

n = len(room_walls[name]) # every room is n x n
mid = n // 2

# the four doors of a room, as (row, col) in the mundane grid
doors = {"L": (mid, 0), "R": (mid, n - 1), "T": (0, mid), "B": (n - 1, mid)}

# level 0: bfs from every door inside one mundane room
# ports are (side, index), and at level 0 the index is always 0
def mundane_table(walls):
    table = {}
    for side in doors:
        start_row, start_col = doors[side]
        if walls[start_row][start_col] != ".":
            continue
        seen = {(start_row, start_col): 0}
        queue = deque([(start_row, start_col)])
        while queue:
            row, col = queue.popleft()
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_row = row + dr
                new_col = col + dc
                if 0 <= new_row < n and 0 <= new_col < n:
                    if walls[new_row][new_col] == "." and (new_row, new_col) not in seen:
                        seen[(new_row, new_col)] = seen[(row, col)] + 1
                        queue.append((new_row, new_col))
        for other_side in doors:
            if other_side != side and doors[other_side] in seen:
                table[((side, 0), (other_side, 0))] = seen[doors[other_side]]
    return table

# build the table of a bigger room out of 25 smaller rooms
# size = how many mundane rooms wide one of the smaller rooms is
def build_table(name, tables, size):
    names = room_names[name]
    graph = {}
    # inside every small room: the distances between its own doors
    for R in range(n):
        for C in range(n):
            small_table = tables[names[R][C]]
            for (port_a, port_b) in small_table:
                a = (R, C) + port_a
                b = (R, C) + port_b
                if a not in graph:
                    graph[a] = []
                graph[a].append((b, small_table[(port_a, port_b)]))
    # between neighbours: right door i meets left door i, bottom door i meets top door i
    nodes = list(graph.keys())
    for (R, C, side, i) in nodes:
        if side == "R" and C + 1 < n and (R, C + 1, "L", i) in graph:
            graph[(R, C, side, i)].append(((R, C + 1, "L", i), 1))
            graph[(R, C + 1, "L", i)].append(((R, C, side, i), 1))
        if side == "B" and R + 1 < n and (R + 1, C, "T", i) in graph:
            graph[(R, C, side, i)].append(((R + 1, C, "T", i), 1))
            graph[(R + 1, C, "T", i)].append(((R, C, side, i), 1))
    # the doors on the outside of the big room get a new number along their side
    outer = {}
    for (R, C, side, i) in nodes:
        if side == "L" and C == 0:
            outer[(R, C, side, i)] = ("L", R * size + i)
        if side == "R" and C == n - 1:
            outer[(R, C, side, i)] = ("R", R * size + i)
        if side == "T" and R == 0:
            outer[(R, C, side, i)] = ("T", C * size + i)
        if side == "B" and R == n - 1:
            outer[(R, C, side, i)] = ("B", C * size + i)
    # dijkstra from every outer door, only keep the distances to other outer doors
    # doors that reach no other outer door never get an entry, so they disappear
    new_table = {}
    for start in outer:
        best = {start: 0}
        heap = [(0, start)]
        while heap:
            dist, node = heapq.heappop(heap)
            if dist > best[node]:
                continue
            for neighbour, weight in graph.get(node, []):
                if neighbour not in best or dist + weight < best[neighbour]:
                    best[neighbour] = dist + weight
                    heapq.heappush(heap, (dist + weight, neighbour))
        for end in outer:
            if end != start and end in best:
                new_table[(outer[start], outer[end])] = best[end]
    return new_table

tables = {}
for name in room_walls:
    tables[name] = mundane_table(room_walls[name])

size = 1
for level in range(expansions + 1):
    new_tables = {}
    for name in room_names:
        new_tables[name] = build_table(name, tables, size)
    tables = new_tables
    size *= n

# the answer is the shortest way from a left door to a right door of T
res = 10**30
for key in tables["T"]:
    port_a, port_b = key
    if port_a[0] == "L" and port_b[0] == "R":
        res = min(res, tables["T"][key])

print(f"Part one: {res}")
