import re
import sys
from math import isqrt

m = re.match(
    r"Seed: (\w*)\nPassword start: (\d*)\nPassword length: (\d*)",
    sys.stdin.read().strip(),
)
SEED, START, LENGTH = m.group(1), int(m.group(2)), int(m.group(3))


def solve(offset=0):
    n = len(SEED)
    res = ""
    for k in range(LENGTH):
        p = START - 1 + k + offset
        while n <= p:
            q = p - n
            x = (1 + isqrt(1 + 8 * q)) >> 1
            t = q - (x * (x - 1) >> 1)
            p = 2 * x - 2 - t
        res += SEED[p]
    return res


print(f"Part 1: {solve()}")
print(f"Part 2: {solve(100000000000000)}")
