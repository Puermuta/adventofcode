# part 2
import copy
from fractions import Fraction
from itertools import chain

instructions = []
mapped_points = dict()
with open("input.txt", encoding = "utf-8") as f:
    for line in f:
        line = line.strip("\n")
        if not line:
            continue
        node = line.split(" ")[0]
        instruction = line.split(" ")[2:]
        instructions.append((node, instruction))

        if instruction[0] == "at":
            coords = (instruction[1]).split(",")
            x = int(coords[0])
            y = int(coords[1])

            mapped_points[node] = (x, y)

to_add = []
for point, instruction in instructions:
    if instruction[0][0] == "-" or instruction[0][0] == "+":
        new_instruction = copy.deepcopy(instruction)
        change = new_instruction[0].split(",")
        dx = int(change[0]) * -1
        dy = int(change[1]) * -1
        if dy >= 0:
            dy = "+" + str(dy)
        if dx >= 0:
            dx = "+" + str(dx)
        new_instruction[0] = str(dx) + "," + str(dy)
        new_instruction[-1] = point
        to_add.append((instruction[-1], new_instruction))


def parse(point, line):
    # from
    if line[0][0] == "-" or line[0][0] == "+":
        if line[-1] not in mapped_points:
            return False
        
        change = line[0].split(",")
        dx = int(change[0])
        dy = int(change[1])
        x = int(mapped_points[line[-1]][0] + dx)
        y = int(mapped_points[line[-1]][1] + dy)
        mapped_points[point] = (x, y)

        return True
    
    # between
    if line[0] == "between":
        if line[1] in mapped_points and line[3] in mapped_points:
            
            p1 = mapped_points[line[1]]
            p2 = mapped_points[line[3]]

            x = int((p1[0] + p2[0]) // 2)
            y = int((p1[1] + p2[1]) // 2)

            mapped_points[point] = (x, y)

            return True
        elif point in mapped_points and line[1] in mapped_points:
            p1 = mapped_points[point]
            p2 = mapped_points[line[1]]

            x = int(2 * p1[0] - p2[0])
            y = int(2 * p1[1] - p2[1])

            mapped_points[line[3]] = (x, y)

            return True
        elif point in mapped_points and line[3] in mapped_points:
            p1 = mapped_points[point]
            p2 = mapped_points[line[3]]

            x = int(2 * p1[0] - p2[0])
            y = int(2 * p1[1] - p2[1])

            mapped_points[line[1]] = (x, y)

            return True
        else:
            return False

def solve(target, axis):
    # Every instruction is a linear equation: {name: factor, ...} = value
    equations = []
    for point, line in instructions:
        if line[0] == "at":
            value = int(line[1].split(",")[axis])
            equations.append(({point: 1}, value))
        elif line[0] == "between":
            row = {point: 2}
            row[line[1]] = row.get(line[1], 0) - 1
            row[line[3]] = row.get(line[3], 0) - 1
            equations.append((row, 0))
        else:
            value = int(line[0].split(",")[axis])
            row = {point: 1}
            row[line[-1]] = row.get(line[-1], 0) - 1
            equations.append((row, value))

    # Gaussian elimination. pivots[name] is a row where name has factor 1,
    # and no other pivot name appears in any pivot row.
    pivots = dict()
    for row, value in equations:
        row = {name: Fraction(factor) for name, factor in row.items() if factor != 0}
        value = Fraction(value)

        # Replace names we already have a pivot for
        for name in [name for name in row if name in pivots]:
            factor = row.pop(name)
            pivot_row, pivot_value = pivots[name]
            for other, other_factor in pivot_row.items():
                if other == name:
                    continue
                row[other] = row.get(other, 0) - factor * other_factor
                if row[other] == 0:
                    del row[other]
            value -= factor * pivot_value

        if not row:
            continue

        # Make the first name a new pivot
        name = next(iter(row))
        factor = row[name]
        row = {other: other_factor / factor for other, other_factor in row.items()}
        value /= factor

        # Remove the new pivot from the old pivot rows
        for old_name, (old_row, old_value) in pivots.items():
            if name in old_row:
                old_factor = old_row.pop(name)
                for other, other_factor in row.items():
                    if other == name:
                        continue
                    old_row[other] = old_row.get(other, 0) - old_factor * other_factor
                    if old_row[other] == 0:
                        del old_row[other]
                pivots[old_name] = (old_row, old_value - old_factor * value)

        pivots[name] = (row, value)

    if target in pivots and len(pivots[target][0]) == 1:
        return int(pivots[target][1])
    return None


X = None
current = len(mapped_points)
while not X:
    
    for key, value in chain(instructions, to_add):
        parse(key, value)

    if "X" in mapped_points:
        X = mapped_points["X"]
        break
    if len(mapped_points) == current:
        # Stepping can't get further, so solve all the instructions together
        print("Cyclic, solving as equations")
        mapped_points["X"] = (solve("X", 0), solve("X", 1))
        X = mapped_points["X"]
        break
    current = len(mapped_points)


print(mapped_points["X"])
print(f"Part two: {mapped_points['X']}") 
