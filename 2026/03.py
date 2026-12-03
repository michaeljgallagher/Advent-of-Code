import sys
from itertools import permutations

TREES = {
    complex(i, j)
    for i, row in enumerate(sys.stdin.read().splitlines())
    for j, c in enumerate(row)
    if c == "#"
}

p1 = p2 = 0
for u, v in permutations(TREES, 2):
    d = v - u
    if u + d * 1j in TREES and v + d * 1j in TREES:
        p1 += not (d.real and d.imag)
        p2 += 1

print(f"Part 1: {p1 >> 2}")
print(f"Part 2: {p2 >> 2}")
