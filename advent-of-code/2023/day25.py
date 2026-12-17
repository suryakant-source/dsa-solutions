"""Advent of Code 2023, day 25."""

import sys
from pathlib import Path


def parse(text):
    graph = {}
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        left, right = line.split(": ")
        targets = right.split()
        graph.setdefault(left, set()).update(targets)
        for target in targets:
            graph.setdefault(target, set()).add(left)
    return graph


def min_cut(graph):
    """Stoer-Wagner: returns (weight, one side of the cut as a set)."""
    nodes = list(graph)
    weights = {n: {m: 1 for m in graph[n]} for n in nodes}
    best = None
    groups = {n: {n} for n in nodes}
    active = set(nodes)
    while len(active) > 1:
        order = []
        remaining = set(active)
        first = next(iter(remaining))
        conn = {n: 0 for n in remaining}
        prev = None
        while remaining:
            pick = max(remaining, key=lambda n: (conn[n], n))
            remaining.discard(pick)
            order.append(pick)
            prev = pick
            for other, w in weights[pick].items():
                if other in remaining:
                    conn[other] += w
        last = order[-1]
        second = order[-2]
        cut = conn[last]
        if best is None or cut < best[0]:
            best = (cut, set(groups[last]))
        groups[second] |= groups[last]
        for other, w in weights[last].items():
            if other == second:
                continue
            weights[second][other] = weights[second].get(other, 0) + w
            weights[other][second] = weights[other].get(second, 0) + w
            weights[other].pop(last, None)
        weights[second].pop(last, None)
        active.discard(last)
    return best


def part_one(graph):
    cut, side = min_cut(graph)
    return len(side) * (len(graph) - len(side))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    graph = parse(text)
    print("part 1:", part_one(graph))


if __name__ == "__main__":
    main()
