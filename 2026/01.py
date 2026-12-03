import sys
from collections import Counter
from math import prod

COUNTS = Counter(map(int, sys.stdin.read().split())).most_common()

print(f"Part 1: {prod(x for x, _ in COUNTS[:3])}")
print(f"Part 2: {prod(x for x, _ in COUNTS[-3:])}")
