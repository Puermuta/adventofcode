# part 1

waypoints = {"r" : 1, "o" : 2, "y" : 3, "g" : 4, "b" : 5, "v" : 6}

res = 0
with open("input.txt", encoding = "utf-8") as f:
    current = 1
    for line in f:
        line = line.strip("\n")

        for c in line: 
            nxt = waypoints[c]
            if current >= nxt:
                res += nxt + 6 - current
            else:
                res += nxt - current

            current = nxt

print(f"Part one: {res}")

# part 2
waypoints = {"r" : 1, "o" : 2, "y" : 3, "g" : 4, "b" : 5, "v" : 6}

res = 0
with open("input.txt", encoding = "utf-8") as f:
    current = 1
    for line in f:
        line = line.strip("\n")
        
        print(len(line) * 6 - 5) 
        break



