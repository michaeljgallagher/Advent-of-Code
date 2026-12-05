import sys
from itertools import product
from math import inf

BUTTONS = [b.strip("[]") for b in sys.stdin.read().strip().split()]


def press(cur, btn):
    match btn:
        case "oct":
            return int(oct(cur)[2:])
        case "bksp":
            return cur // 10
        case _ if btn[0] == "*":
            return cur * int(btn[1:])
        case _ if btn[0] == "/":
            return cur // int(btn[1:])
        case _ if "->" in btn:
            a, b = btn.split("->")
            return int(str(cur).replace(a, b))
        case _:
            return cur * 10 + int(btn)


def solve(n=inf):
    q, seen = {0}, {0}
    while q and n:
        q = {x for cur, btn in product(q, BUTTONS) if (x := press(cur, btn)) < 10000}
        q -= seen
        seen |= q
        n -= 1
    return sum(seen)


print(f"Part 1: {solve(3)}")
print(f"Part 2: {solve()}")
