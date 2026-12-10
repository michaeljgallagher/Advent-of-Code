import heapq
import math
import sys

GRIDS = [x.splitlines() for x in sys.stdin.read().strip().split("\n\n")]
DIRS = (1, 0), (-1, 0), (0, 1), (0, -1)


def step(p, d):
    return p[0] + d[0], p[1] + d[1]


def distances(g, src):
    dist = {src: 0}
    q = [src]
    for p in q:
        for d in DIRS:
            i, j = n = step(p, d)
            if g[i][j] != "#" and n not in dist:
                dist[n] = dist[p] + 1
                q.append(n)
    return dist


def find(g, c):
    return [(i, j) for i, row in enumerate(g) for j, v in enumerate(row) if v == c]


def solve(g, pt2=False):
    goal = tuple(find(g, "S"))
    robots = [distances(g, p) for p in goal]
    start = tuple(next(p for p in find(g, "@") if p in dist) for dist in robots)
    if not pt2:
        return sum(dist[p] for dist, p in zip(robots, start))

    def h(state):
        return max(dist[p] for dist, p in zip(robots, state))

    neighbours = [
        {p: tuple(n if (n := step(p, d)) in dist else p for d in DIRS) for p in dist}
        for dist in robots
    ]

    def move(state, k):
        return tuple(nb[p][k] for nb, p in zip(neighbours, state))

    best = {start: 0}
    pq = [(h(start), 0, start)]
    while pq:
        _, steps, cur = heapq.heappop(pq)
        if cur == goal:
            return steps
        if best[cur] < steps:
            continue
        for nxt in (move(cur, k) for k in range(len(DIRS))):
            if steps + 1 < best.get(nxt, math.inf):
                best[nxt] = steps + 1
                heapq.heappush(pq, (steps + 1 + h(nxt), steps + 1, nxt))


print(f"Part 1: {math.prod(solve(g) for g in GRIDS)}")
print(f"Part 2: {math.prod(solve(g, True) for g in GRIDS)}")
