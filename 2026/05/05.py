# part 1
import math
from itertools import product

def octate(number):
    if number == 0:
        return 0
    length = 0
    while 8 ** (length + 1) <= number:
        length += 1

    res = 0
    while length >= 0:
        digit = number // 8 ** length
        res = res * 10 + digit
        number %= 8 ** length
        length -= 1
    return res

def bksp(number):
    return number // 10

def six(number):
    return number * 10 + 6

def times_nine(number):
    return number * 9

def ones_to_nine(number):
    number = str(number)
    number = number.replace("1", "9")
    return int(number)

def div_three(number):
    return number // 3

def times_seven(number):
    return number * 7

def zero_to_nine(number):
    number = str(number)
    number = number.replace("0", "9")
    return int(number)

def three(number):
    return number * 10 + 3

def dummy(number):
    return number

functions = [octate, bksp, six, times_nine, ones_to_nine, div_three, times_seven, zero_to_nine, three]

seen = set()
res = 0
for a, b, c in product(functions, repeat = 3):
    number = c(b(a(0)))

    if number not in seen:
        seen.add(number)
        res += number

print(f"Part one: {res}")

# part 2
import math
from itertools import product

def octate(number):
    if number == 0:
        return 0
    length = 0
    while 8 ** (length + 1) <= number:
        length += 1

    res = 0
    while length >= 0:
        digit = number // 8 ** length
        res = res * 10 + digit
        number %= 8 ** length
        length -= 1
    return res

def bksp(number):
    return number // 10

def six(number):
    return number * 10 + 6

def times_nine(number):
    return number * 9

def ones_to_nine(number):
    number = str(number)
    number = number.replace("1", "9")
    return int(number)

def div_three(number):
    return number // 3

def times_seven(number):
    return number * 7

def zero_to_nine(number):
    number = str(number)
    number = number.replace("0", "9")
    return int(number)

def three(number):
    return number * 10 + 3

def dummy(number):
    return number

functions = [octate, bksp, six, times_nine, ones_to_nine, div_three, times_seven, zero_to_nine, three]

seen = set()
res = 0
numbers = [0]
while numbers:    
    number = numbers.pop()
    
    for func in functions:
        new_num = func(number)
        if new_num not in seen and new_num < 10000:
            numbers.append(new_num)
            seen.add(new_num)
            res += new_num


print(f"Part two: {res}")

