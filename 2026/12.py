import re
import sys
from itertools import combinations
from math import isqrt

import networkx as nx


def room(s):
    return {
        (i, j): v for i, row in enumerate(s.splitlines()) for j, v in enumerate(row)
    }


ROOMS = {
    name: (room(recursive), room(mundane))
    for name, recursive, mundane in re.findall(
        r'Room "(.)":\n\n(.*?)\n\n(.*?)(?:\n\n|$)', sys.stdin.read().strip(), re.DOTALL
    )
}


def compose(grid, inner):
    G = nx.Graph()
    for (i, j), c in grid.items():
        for (a, b), w in inner[c].items():
            G.add_edge((i, j, a), (i, j, b), weight=w)
        G.add_edge((i, j, "E"), (i, j + 1, "W"), weight=1)
        G.add_edge((i, j, "S"), (i + 1, j, "N"), weight=1)
    n, m = isqrt(len(grid)), isqrt(len(grid)) // 2
    door = {
        "N": (0, m, "N"),
        "S": (n - 1, m, "S"),
        "W": (m, 0, "W"),
        "E": (m, n - 1, "E"),
    }
    lengths = {a: nx.single_source_dijkstra_path_length(G, door[a]) for a in door}
    return {
        (a, b): lengths[a][door[b]]
        for a, b in combinations(door, 2)
        if door[b] in lengths[a]
    }


dist = {".": dict.fromkeys(combinations("NSWE", 2), 0), "#": {}}
dist = {name: compose(mundane, dist) for name, (_, mundane) in ROOMS.items()}
for _ in range(9):
    dist = {name: compose(recursive, dist) for name, (recursive, _) in ROOMS.items()}

print(f"Part 1: {dist['T']['W', 'E']}")
