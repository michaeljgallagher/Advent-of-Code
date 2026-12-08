import sys

import z3

PX = z3.Function("PX", z3.StringSort(), z3.RealSort())
PY = z3.Function("PY", z3.StringSort(), z3.RealSort())

s = z3.Solver()
for line in sys.stdin.read().strip().splitlines():
    match [z3.StringVal(w) if w.isupper() else w for w in line.split()]:
        case [a, "is", "at", xy]:
            x, y = map(int, xy.split(","))
            s.add(PX(a) == x, PY(a) == y)
        case [a, "is", d, "from", b]:
            dx, dy = map(int, d.split(","))
            s.add(PX(a) == PX(b) + dx, PY(a) == PY(b) + dy)
        case [a, "is", "between", b, "and", c]:
            s.add(2 * PX(a) == PX(b) + PX(c), 2 * PY(a) == PY(b) + PY(c))
        case _:
            raise ValueError(line)

s.check()
m = s.model()
SHOVEL, X = z3.StringVal("SHOVEL"), z3.StringVal("X")
print("Part 1:", f"{m.eval(PX(SHOVEL))},{m.eval(PY(SHOVEL))}")
print("Part 2:", f"{m.eval(PX(X))},{m.eval(PY(X))}")
