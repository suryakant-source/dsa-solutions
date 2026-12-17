"""Advent of Code 2024, day 23."""

import sys
from pathlib import Path


def parse(text):
    edges = {}
    for line in text.strip().split("\n"):
        if not line.strip():
            continue
        a, b = line.split("-")
        edges.setdefault(a, set()).add(b)
        edges.setdefault(b, set()).add(a)
    return edges


def part_one(edges):
    triples = set()
    for a in edges:
        for b in edges[a]:
            for c in edges[b]:
                if c != a and a in edges[c]:
                    triples.add(tuple(sorted((a, b, c))))
    return sum(1 for t in triples if any(name.startswith("t") for name in t))


def largest_clique(edges):
    best = []

    def expand(current, candidates):
        nonlocal best
        if not candidates:
            if len(current) > len(best):
                best = list(current)
            return
        for node in list(candidates):
            if len(current) + len(candidates) <= len(best):
                return
            expand(current + [node], candidates & edges[node])
            candidates = candidates - {node}

    expand([], set(edges))
    return ",".join(sorted(best))


def part_two(edges):
    return largest_clique(edges)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    edges = parse(text)
    print("part 1:", part_one(edges))
    print("part 2:", part_two(edges))


if __name__ == "__main__":
    main()
