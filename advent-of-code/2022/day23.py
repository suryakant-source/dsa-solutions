#!/usr/bin/env python3
"""AoC 2022 Day 23: Unstable Diffusion."""
import sys

ORDER = ["N", "S", "W", "E"]


def step(elves, order):
    checks = {
        "N": [(-1, -1), (-1, 0), (-1, 1)],
        "S": [(1, -1), (1, 0), (1, 1)],
        "W": [(-1, -1), (0, -1), (1, -1)],
        "E": [(-1, 1), (0, 1), (1, 1)],
    }
    proposals = {}
    for (r, c) in elves:
        if not any((r + dr, c + dc) in elves
                   for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)):
            continue
        for d in order:
            if all((r + dr, c + dc) not in elves for dr, dc in checks[d]):
                dr, dc = checks[d][1]
                proposals.setdefault((r + dr, c + dc), []).append((r, c))
                break
    moved = False
    for target, sources in proposals.items():
        if len(sources) == 1:
            elves.remove(sources[0])
            elves.add(target)
            moved = True
    return moved


def main():
    elves = set()
    for r, line in enumerate(open("input.txt").read().splitlines()):
        for c, ch in enumerate(line):
            if ch == "#":
                elves.add((r, c))
    order = list(ORDER)
    rounds = 0
    while True:
        moved = step(elves, order)
        rounds += 1
        order = order[1:] + order[:1]
        if rounds == 10:
            rs = [e[0] for e in elves]
            cs = [e[1] for e in elves]
            area = (max(rs) - min(rs) + 1) * (max(cs) - min(cs) + 1)
            print("Part 1:", area - len(elves))
        if not moved:
            print("Part 2:", rounds)
            break


if __name__ == "__main__":
    main()
