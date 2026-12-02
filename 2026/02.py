from itertools import pairwise

with open("02.txt") as f:
    PROGRAM = f.read().strip()

ROYGBV = {c: i for i, c in enumerate("roygbv")}


def solve(program):
    return sum((ROYGBV[v] - ROYGBV[u]) % 6 or 6 for u, v in pairwise("r" + program))


print(f"Part 1: {solve(PROGRAM)}")
print(f"Part 2: {solve(''.join(c * PROGRAM.count(c) for c in 'rvbgyo'))}")
