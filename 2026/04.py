import sys
from itertools import count

BARCODES = sys.stdin.read().strip().splitlines()


def solve(barcode):
    for size in count(1):
        if all(len(set(barcode[i::size]) - {"?"}) <= 1 for i in range(size)):
            return size


print(f"Part 1: {sum(solve(b) for b in BARCODES)}")
print(f"Part 2: {solve(''.join(BARCODES))}")
