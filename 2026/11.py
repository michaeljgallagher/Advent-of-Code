import sys
from functools import reduce
from math import inf

INSTRUCTIONS = [x.replace("acc = ", "") for x in sys.stdin.read().strip().splitlines()]


def run(acc, inst):
    match inst.split():
        case ["acc", "+", x]:
            return acc + int(x)
        case ["acc", "+", x, *_, ">", y] if acc > int(y):
            return acc + int(x)
        case ["acc", "+", x, *_, "<", y] if acc < int(y):
            return acc + int(x)
        case [x, "-", "acc"]:
            return int(x) - acc
        case [x, "-", "acc", *_, ">", y] if acc > int(y):
            return int(x) - acc
        case [x, "-", "acc", *_, "<", y] if acc < int(y):
            return int(x) - acc
        case _:
            return acc


def unrun(ranges, inst):
    match inst.split():
        case ["acc", "+", x, *cond]:
            inv = lambda lo, hi: (lo - int(x), hi - int(x))
        case [x, "-", "acc", *cond]:
            inv = lambda lo, hi: (int(x) - hi, int(x) - lo)
    match cond:
        case []:
            ran, skipped = (-inf, inf), (1, 0)
        case [*_, ">", y]:
            ran, skipped = (int(y) + 1, inf), (-inf, int(y))
        case [*_, "<", y]:
            ran, skipped = (-inf, int(y) - 1), (int(y), inf)
    out = []
    for lo, hi in ranges:
        for (a, b), (clo, chi) in ((inv(lo, hi), ran), ((lo, hi), skipped)):
            if max(a, clo) <= min(b, chi):
                out.append((max(a, clo), min(b, chi)))
    merged = []
    for lo, hi in sorted(out):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


print(f"Part 1: {reduce(run, INSTRUCTIONS, 2026)}")
print(
    f"Part 2: {sum(hi - lo + 1 for lo, hi in reduce(unrun, reversed(INSTRUCTIONS), [(2026, 2026)]))}"
)
