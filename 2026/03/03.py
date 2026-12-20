# Part 1
ref_matrix = []
with open("input.txt", encoding = "utf-8") as f:
    for line in f:
        line = line.strip("\n")
        ref_matrix.append(list(line))

def diagonal_search(matrix, x, y):
    res = 0
    px = x + 1
    py = y + 1
    
    while (px < len(matrix[0]) and py < len(matrix)):
        if (matrix[py][px] == "#"
            and matrix[y][px] == "#"
            and matrix[py][x] == "#"):
            res += 1

        px += 1
        py += 1

    return res
res = 0
for y, row in enumerate(ref_matrix):
    for x, point in enumerate(row):
        if point == "#":
            res += diagonal_search(ref_matrix, x, y)

print(f"Part one: {res}")

# Part 2
from itertools import combinations

res = 0
matrix = []
points = []
with open("input.txt", encoding = "utf-8") as f:
    for y, line in enumerate(f):
        line = line.strip("\n")
        matrix.append(list(line))
        for x, c in enumerate(line):
            if c == "#":
                points.append((x, y))

point_set = set(points)

for ((x1, y1), (x2, y2)) in combinations(points, 2):
    sx = x1 + x2 # 2 * midpoint x
    sy = y1 + y2 # 2 * midpoint y
    dx = x2 - x1 # diagonal vector
    dy = y2 - y1

    if (sx - dy) % 2 != 0 or (sy + dx) % 2 != 0:
        continue

    c3 = ((sx - dy) // 2, (sy + dx) // 2)
    c4 = ((sx + dy) // 2, (sy - dx) // 2)

    if c3 in point_set and c4 in point_set:
        res += 1

res //= 2

print(f"Part two: {res}")
