
# part 1
numbers = {}

with open("input.txt", encoding="utf-8") as f:
    for line in f:
        line = int(line[:-1])
        if line not in numbers:
            numbers[line] = 1
        else:
            numbers[line] += 1

res = 1
for i in range(3):
    most_often = max(numbers, key = numbers.get)
    res *= most_often
    numbers[most_often] = 0

print(f"Part one: {res}")

# part 2
numbers = {}
with open("input.txt", encoding="utf-8") as f:
    for line in f:
        line = int(line[:-1])
        if line not in numbers:
            numbers[line] = 1
        else:
            numbers[line] += 1

res = 1
for i in range(3):
    least_often = min(numbers, key = numbers.get)
    res *= least_often
    numbers[least_often] = 9999
print(f"Part two: {res}")
