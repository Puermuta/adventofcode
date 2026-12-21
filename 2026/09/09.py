# part 1
from copy import deepcopy
from pprint import pprint

board = []
with open("input.txt", encoding = "utf-8") as f:
    for line in f:
        line = line.strip("\n")
        board.append(list(line))

# removes edge cases of corners and such.
board = [["#"] + row + ["#"] for row in board]          
width = len(board[0])
board = [["#"] * width] + board + [["#"] * width]

def parse_point(board, x, y):
    """
    Returns True if nothing needs to be done, False if something was done.
    """
    if board[y][x] != ".":
        return True

    accum = 0
    # 0001, upper
    if (board[y - 1][x] == "|" or 
        board[y - 1][x] == "F" or
        board[y - 1][x] == "7"):
        accum += int("0001", 2)

    # 0010, right
    if (board[y][x + 1] == "-" or 
        board[y][x + 1] == "7" or
        board[y][x + 1] == "J"):
        accum += int("0010", 2)

    # 0100, bottom
    if (board[y + 1][x] == "|" or 
        board[y + 1][x] == "J" or
        board[y + 1][x] == "L"):
        accum += int("0100", 2)

    # 1000, left
    if (board[y][x - 1] == "-" or 
        board[y][x - 1] == "L" or
        board[y][x - 1] == "F"):
        accum += int("1000", 2) 

    if (accum == int("0011", 2)):
        board[y][x] = "L"
    elif (accum == int("0101", 2)): 
        board[y][x] = "|"
    elif (accum == int("1001", 2)): 
        board[y][x] = "J"
    elif (accum == int("0110", 2)): 
        board[y][x] = "F"
    elif (accum == int("1010", 2)): 
        board[y][x] = "-"
    elif (accum == int("1100", 2)): 
        board[y][x] = "7"

    if board[y][x] != ".":
        return False

    if (board[y - 1][x] == "."):
        accum += int("0001", 2)
    if (board[y][x + 1] == "."):
        accum += int("0010", 2)
    if (board[y + 1][x] == "."):
        accum += int("0100", 2)
    if (board[y][x - 1] == "."):
        accum += int("1000", 2)

    if (accum == int("0011", 2)):
        board[y][x] = "L"
    elif (accum == int("0101", 2)): 
        board[y][x] = "|"
    elif (accum == int("1001", 2)): 
        board[y][x] = "J"
    elif (accum == int("0110", 2)): 
        board[y][x] = "F"
    elif (accum == int("1010", 2)): 
        board[y][x] = "-"
    elif (accum == int("1100", 2)): 
        board[y][x] = "7"
    else:
        return True 

    return False

unchanged = False
while not unchanged:
    unchanged = True
    for y, row in enumerate(board):
        for x, value in enumerate(row):
            if value == "#": continue
            unchanged &= parse_point(board, x, y)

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

pprint(board)
total_cost = 0
for y, row in enumerate(board):
    for x, point in enumerate(row):
        total_cost += cost_matrix[point] * (1 + y + x * 1000)

print(total_cost)

"""
| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print.
"""
