# part 1
instructions = dict()
mapped_points = dict()
with open("input.txt", encoding = "utf-8") as f:
    for line in f:
        line = line.strip("\n")
        node = line.split(" ")[0]
        instructions[node] = line.split(" ")[2:]

        if instructions[node][0] == "at":
            coords = (instructions[node][1]).split(",")
            x = int(coords[0])
            y = int(coords[1])

            mapped_points[node] = (x, y)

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
        if line[1] not in mapped_points or line[3] not in mapped_points:
            return False

        p1 = mapped_points[line[1]]
        p2 = mapped_points[line[3]]


        x = int((p1[0] + p2[0]) / 2)
        y = int((p1[1] + p2[1]) / 2)

        mapped_points[point] = (x, y)

        return True

SHOVEL = None
while not SHOVEL:
    for key, value in instructions.items():
        if key in mapped_points:
            continue

        if parse(key, value) and key == "SHOVEL":
            SHOVEL = mapped_points["SHOVEL"]

print(f"Part one: {mapped_points['SHOVEL']}") 


