import sys

G = sys.stdin.read().strip().splitlines()
# direction bits: up=1, right=2, down=4, left=8
P = {"|": 5, "-": 10, "F": 6, "7": 12, "L": 3, "J": 9}
C = dict(zip(P.values(), (2, 3, 5, 7, 11, 13)))
DIRS = ((-1, 0, 1, 4), (0, 1, 2, 8), (1, 0, 4, 1), (0, -1, 8, 2))


def find(parent, u):
    while parent[u] != u:
        parent[u] = parent[parent[u]]
        u = parent[u]
    return u


def links(g, u):
    i, j = u
    return [((i + di, j + dj), bit, opp) for di, dj, bit, opp in DIRS if g[u] & bit]


def propagate(g):
    changed = False
    for u in g:
        fixed = 0
        for v, bit, opp in links(g, u):
            if not g.get(v, 0) & opp:
                g[u] &= ~bit
                changed = True
            elif g[v].bit_count() == 2:
                fixed |= bit
        if fixed.bit_count() == 2 and g[u] != fixed:
            g[u], changed = fixed, True
    return changed


def no_small_loops(g):
    p = {u: u for u in g}
    for u in g:
        if g[u].bit_count() == 2:
            for v, _, _ in links(g, u):
                p[find(p, u)] = find(p, v)
    changed = False
    for u in g:
        for v, bit, opp in links(g, u):
            if g[u].bit_count() > 2 < g[v].bit_count() and find(p, u) == find(p, v):
                g[u] &= ~bit
                g[v] &= ~opp
                changed = True
    return changed


def solve(pt2=False):
    g = {
        (i, j): P.get(x, 0 if x == "#" else 15)
        for i, row in enumerate(G)
        for j, x in enumerate(row)
    }
    while propagate(g) or (pt2 and no_small_loops(g)):
        pass
    return sum(C[m] * (1 + i + 1000 * j) for (i, j), m in g.items() if m in C)


print(f"Part 1: {solve()}")
print(f"Part 2: {solve(True)}")
