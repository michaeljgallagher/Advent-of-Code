import sys
from collections import defaultdict, deque

G = defaultdict(list)
for line in sys.stdin.read().strip().splitlines():
    u, vs = line.split("-")
    for v in vs.split(","):
        G[int(u)].append(int(v))
        G[int(v)].append(int(u))

CORNERS = [u for u in G if len(G[u]) == 2]


def part_one():
    q = deque(CORNERS)
    seen = set()
    while q:
        if len(q) == 1:
            return q.pop()
        for _ in range(len(q)):
            u = q.popleft()
            for v in G[u]:
                if v in seen:
                    continue
                seen.add(v)
                q.append(v)


def bfs(start):
    q = deque([start])
    dist = {start: 0}
    while q:
        u = q.popleft()
        for v in G[u]:
            if v in dist:
                continue
            dist[v] = dist[u] + 1
            q.append(v)
    return dist


def part_two():
    n = round(len(G) ** 0.5) - 1
    dA = bfs(CORNERS[0])
    dB = bfs(next(u for u in CORNERS if dA[u] == n))
    A = {1: 47 + 30j, 2: 29 + 59j, 3: 56 + 35j}
    P = {u: complex(dA[u] + dB[u] - n, dA[u] - dB[u] + n) / 2 for u in G}
    Q = {u: z.conjugate() for u, z in P.items()}
    z = next(
        A[1] + r * (R[2026] - R[1])
        for R in (P, Q)
        for r in (1, 1j, -1, -1j)
        if all(A[1] + r * (R[u] - R[1]) == A[u] for u in A)
    )
    return f"{int(z.real)},{int(z.imag)}"


print(f"Part 1: {part_one()}")
print(f"Part 2: {part_two()}")
