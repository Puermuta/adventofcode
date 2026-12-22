# part 1
prompts = []
with open("input.txt", encoding = "utf-8") as file:
    for line in file.read().splitlines():
        prompts.append(line)

acc = 2026
for prompt in prompts:
    if " if " in prompt:
        prompt += " else acc"

    exec(prompt)

print(f"Part one: {acc}")

# part 2
prompts = []
with open("input.txt", encoding = "utf-8") as file:
    for line in file.read().splitlines():
        prompts.append(line)

GOAL = 2026
BIG = 10**30

# counts: list of (start, end, count), sorted and not overlapping.
# Every value from start to end is reached by exactly `count` inputs.
counts = [(-BIG, BIG, 1)]

def tidy(intervals):
    """Adds overlapping intervals together and returns sorted, non-overlapping ones."""
    changes = dict()
    for start, end, count in intervals:
        changes[start] = changes.get(start, 0) + count
        changes[end + 1] = changes.get(end + 1, 0) - count

    result = []
    running = 0
    points = sorted(changes)
    for i, point in enumerate(points[:-1]):
        running += changes[point]
        if running == 0:
            continue
        # join with the previous interval if the count is the same
        if result and result[-1][2] == running and result[-1][1] == point - 1:
            result[-1] = (result[-1][0], points[i + 1] - 1, running)
        else:
            result.append((point, points[i + 1] - 1, running))
    return result

for prompt in prompts:
    words = prompt.split(" ")

    # acc = acc + 48   or   acc = 1538 - acc
    if words[2] == "acc":
        operation = "add"
        value = int(words[4])
    else:
        operation = "mirror"
        value = int(words[2])

    # optional: if acc < 460
    condition = None
    if " if " in prompt:
        condition = words[-2]
        threshold = int(words[-1])

    new_counts = []
    for start, end, count in counts:
        # the values in start..end where the condition is true
        if condition is None:
            true_start, true_end = start, end
        elif condition == "<":
            true_start, true_end = start, min(end, threshold - 1)
        else:
            true_start, true_end = max(start, threshold + 1), end

        # the part where the condition is true gets moved
        if true_start <= true_end:
            if operation == "add":
                new_counts.append((true_start + value, true_end + value, count))
            else:
                new_counts.append((value - true_end, value - true_start, count))

        # the rest stays the same
        if start < true_start:
            new_counts.append((start, min(end, true_start - 1), count))
        if true_end < end:
            new_counts.append((max(start, true_end + 1), end, count))

    counts = tidy(new_counts)

res = 0
for start, end, count in counts:
    if start <= GOAL <= end:
        res = count

print(f"Part two: {res}")
