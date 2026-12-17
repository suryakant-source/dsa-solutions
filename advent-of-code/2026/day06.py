"""Advent of Code 2026, day 6."""

import sys
from collections import deque
from pathlib import Path

TARGETS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}


def parse(text):
    graph = {}
    for line in text.strip().split("\n"):
        left, right = line.split("-")
        for node in [left] + right.split(","):
            graph.setdefault(node, set())
        for node in right.split(","):
            graph[left].add(node)
            graph[node].add(left)
    return graph


def distances(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def part_one(graph):
    best = None
    best_ecc = None
    for node in graph:
        ecc = max(distances(graph, node).values())
        if best_ecc is None or ecc < best_ecc:
            best, best_ecc = node, ecc
    return int(best)


def layout(graph):
    corner = next(n for n in graph if len(graph[n]) == 2)
    n1, n2 = sorted(graph[corner])
    dc = distances(graph, corner)
    dn1 = distances(graph, n1)
    size = max(dc.values()) // 2 + 1
    e1 = next(
        n
        for n, d in dc.items()
        if d == size - 1 and dn1[n] == size - 2 and len(graph[n]) == 2
    )
    de1 = distances(graph, e1)
    coords = {}
    for node, d in dc.items():
        i = (size - 1 - (de1[node] - d)) // 2
        coords[node] = (i, d - i)
    return coords


def transform(coords):
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                def apply(point, swap=swap, sx=sx, sy=sy):
                    i, j = point
                    if swap:
                        i, j = j, i
                    return (sx * i, sy * j)
                ax, ay = apply(coords["1"])
                tx = TARGETS["1"][0] - ax
                ty = TARGETS["1"][1] - ay
                if all(
                    (apply(coords[n])[0] + tx, apply(coords[n])[1] + ty) == TARGETS[n]
                    for n in ("2", "3")
                ):
                    return apply, (tx, ty)
    raise ValueError("no transform")


def part_two(graph, target="2026"):
    coords = layout(graph)
    apply, t = transform(coords)
    ax, ay = apply(coords[target])
    return (ax + t[0], ay + t[1])


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    graph = parse(text)
    print("part 1:", part_one(graph))
    print("part 2:", part_two(graph))


if __name__ == "__main__":
    main()
