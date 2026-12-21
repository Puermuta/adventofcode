# part 2
import sys
from copy import deepcopy
from pprint import pprint

sys.setrecursionlimit(100000)

board = []
with open(sys.argv[1] if len(sys.argv) > 1 else "input.txt", encoding = "utf-8") as f:
    for line in f:
        line = line.strip("\n")
        if line:
            board.append(list(line))

# removes edge cases of corners and such.
board = [["#"] + row + ["#"] for row in board]
width = len(board[0])
board = [["#"] * width] + board + [["#"] * width]
height = len(board)

# directions as bits, same order as in part one
UP    = int("0001", 2)
RIGHT = int("0010", 2)
DOWN  = int("0100", 2)
LEFT  = int("1000", 2)

# (bit, dx, dy, bit on the neighbour that points back)
directions = [
    (UP,     0, -1, DOWN),
    (RIGHT,  1,  0, LEFT),
    (DOWN,   0,  1, UP),
    (LEFT,  -1,  0, RIGHT),
]

shapes = {
    "L" : UP | RIGHT,
    "|" : UP | DOWN,
    "J" : UP | LEFT,
    "F" : RIGHT | DOWN,
    "-" : RIGHT | LEFT,
    "7" : DOWN | LEFT,
}
shape_from_bits = {bits: shape for shape, bits in shapes.items()}

def count(bits):
    return bin(bits).count("1")

# sure[y][x]: connections we know are there
# possible[y][x]: connections that could still be there
sure = [[0] * width for _ in range(height)]
possible = [[0] * width for _ in range(height)]
cells = []
for y, row in enumerate(board):
    for x, value in enumerate(row):
        if value == "#":
            continue
        cells.append((x, y))
        if value == ".":
            possible[y][x] = UP | RIGHT | DOWN | LEFT
        else:
            sure[y][x] = shapes[value]
            possible[y][x] = shapes[value]


def find(parent, a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a


def check_loops(sure, possible):
    """
    Groups the tiles into path pieces using the sure connections.
    Returns False if a small closed loop exists, otherwise removes every
    connection that would close a small loop and returns True if it changed anything.
    """
    parent = {cell: cell for cell in cells}
    size = {cell: 1 for cell in cells}
    for x, y in cells:
        for bit, dx, dy, back in (directions[1], directions[2]):
            if sure[y][x] & bit:
                a = find(parent, (x, y))
                b = find(parent, (x + dx, y + dy))
                if a == b:
                    # a closed loop, only allowed if it is the whole board
                    if size[a] != len(cells):
                        return None
                    continue
                parent[a] = b
                size[b] += size[a]

    changed = False
    for x, y in cells:
        if count(sure[y][x]) != 1:
            continue
        for bit, dx, dy, back in directions:
            if not possible[y][x] & bit or sure[y][x] & bit:
                continue
            a = find(parent, (x, y))
            if a == find(parent, (x + dx, y + dy)) and size[a] != len(cells):
                # joining the two ends of the same piece would close a small loop
                possible[y][x] &= ~bit
                possible[y + dy][x + dx] &= ~back
                changed = True
    return changed


def propagate(sure, possible):
    """
    Deduces as much as possible. Returns False if the board can't be solved.
    """
    unchanged = False
    while not unchanged:
        unchanged = True
        for x, y in cells:
            before = (sure[y][x], possible[y][x])

            for bit, dx, dy, back in directions:
                # the neighbour can't connect back, so we can't connect to it
                if not possible[y + dy][x + dx] & back:
                    possible[y][x] &= ~bit
                # the neighbour is connected to us, so we are connected to it
                if sure[y + dy][x + dx] & back:
                    sure[y][x] |= bit

            if count(sure[y][x]) == 2:
                possible[y][x] = sure[y][x]
            if count(possible[y][x]) == 2:
                sure[y][x] = possible[y][x]

            if (count(sure[y][x]) > 2 or
                count(possible[y][x]) < 2 or
                sure[y][x] & ~possible[y][x]):
                return False

            if (sure[y][x], possible[y][x]) != before:
                unchanged = False

        # only look for small loops once the simple rules are done
        if unchanged:
            result = check_loops(sure, possible)
            if result is None:
                return False
            if result:
                unchanged = False
    return True


def solve(sure, possible):
    """
    Returns the solved sure grid, or None if there is no solution.
    """
    if not propagate(sure, possible):
        return None

    # find the undecided tile with fewest options
    best = None
    for x, y in cells:
        if count(sure[y][x]) < 2:
            if best is None or count(possible[y][x]) < count(possible[best[1]][best[0]]):
                best = (x, y)
    if best is None:
        return sure

    # guess a connection, and if that fails, guess that it's not there
    x, y = best
    for bit, dx, dy, back in directions:
        if possible[y][x] & bit and not sure[y][x] & bit:
            new_sure = deepcopy(sure)
            new_possible = deepcopy(possible)
            new_sure[y][x] |= bit
            new_sure[y + dy][x + dx] |= back
            result = solve(new_sure, new_possible)
            if result:
                return result

            possible[y][x] &= ~bit
            possible[y + dy][x + dx] &= ~back
            return solve(sure, possible)


sure = solve(sure, possible)

for x, y in cells:
    board[y][x] = shape_from_bits[sure[y][x]]

# removing paddings
board = [row[1:-1] for row in board[1:-1]]

# calculating cost
cost_matrix = {
        "|" : 2,
        "-" : 3,
        "F" : 5,
        "7" : 7,
        "L" : 11,
        "J" : 13,
        "#" : 0,
        "." : 0
}

total_cost = 0
for y, row in enumerate(board):
    for x, point in enumerate(row):
        total_cost += cost_matrix[point] * (1 + y + x * 1000)

print(total_cost)
