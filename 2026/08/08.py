# part 1
from math import isqrt

SEED = "tqwjdmvk"
START = 100000000001622
LENGTH = 16

def L(N):
    return len(SEED) + N * (N + 1) // 2 

def find_seed(position):
    while position > len(SEED):
        N = isqrt(2 * (position - len(SEED)))
        while L(N) < position:               
            N += 1                           
        while L(N - 1) >= position:
            N -= 1
        k = position - L(N - 1)
        position = 2 * N - k
    return SEED[position - 1]

res = ""
for i in range(START, START + LENGTH):
    res += find_seed(i)

print(res)
    

