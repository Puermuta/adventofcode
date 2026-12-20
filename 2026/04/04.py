# part 1
"""
data = []
with open("input.txt", encoding = "utf-8") as f:
    for line in f:
        data.append(line.strip("\n"))


def test_key(key, line) -> bool:
    for i in range(len(line)):
        if line[i] == "?":
            continue

        if key[i % len(key)] != line[i]:
            return False

    return True


keys = ["?", "r", "o", "y", "g", "b", "v"]
res = 0
for line in data:
    base = len(keys)
    current_key = ""
    counter = 0

    while counter < base ** len(line):
        counter += 1
        
        tmp_counter = counter
        current_key = ""
        while tmp_counter != 0:
            current_key += keys[tmp_counter % base]
            tmp_counter = tmp_counter // base

        if test_key(current_key, line):
            res += len(current_key)
            print(current_key, line)
            print("HEY")
            break

print(res)
"""

# part 2
line = ""
with open("input.txt", encoding = "utf-8") as f:
    for l in f:
        line += (l.strip("\n"))

def test_mask(mask, idx, line) -> bool:
    for i in range(len(mask)):
        if i + idx >= len(line):
            return True

        if line[i + idx] == "?":
            continue

        if mask[i] != line[i + idx]:
            if mask[i] == "?":
                mask[i] = line[i + idx]
            else:
                return False
    return True

mask = ""
res = 0

for i in range(1, len(line) + 1):
    mask = ["?" for _ in range(i)]
    mask_idx = 0
    while mask_idx < len(line):
        if test_mask(mask, mask_idx, line) == False:
            break
        mask_idx += i
    if mask_idx > len(line):
        break


print(len(mask))

