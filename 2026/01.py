from collections import Counter
from math import prod


def parse_input():
    with open("01.txt", "r") as f:
        data = f.read()
    return list(map(int, data.splitlines()))


def part_one():
    return prod((x for x, _ in Counter(parse_input()).most_common(3)))


def part_two():
    return prod((x for x, _ in Counter(parse_input()).most_common()[-3:]))


print(f"Part 1: {part_one()}")
print(f"Part 2: {part_two()}")
