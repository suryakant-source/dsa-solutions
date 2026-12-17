#!/usr/bin/env python3
"""AoC 2022 Day 24: Blizzard Basin."""
import sys
from collections import deque


def main():
    grid = [l.rstrip("\n") for l in open("input.txt").read().splitlines() if l.strip()]
    H, W = len(grid), len(grid[0])
    h, w = H - 2, W - 2  # interior size
    bliz = []
    for r in range(1, H - 1):
        for c in range(1, W - 1):
            ch = grid[r][c]
            if ch in "<>^v":
                bliz.append((r, c, ch))

    def blocked(t):
        s = set()
        for r, c, ch in bliz:
            if ch == ">":
                s.add((r, 1 + (c - 1 + t) % w))
            elif ch == "<":
                s.add((r, 1 + (c - 1 - t) % w))
            elif ch == "v":
                s.add((1 + (r - 1 + t) % h, c))
            else:
                s.add((1 + (r - 1 - t) % h, c))
        return s

    start = (0, grid[0].index("."))
    goal = (H - 1, grid[-1].index("."))

    def bfs(pos, target, t0):
        t = t0
        frontier = {pos}
        while True:
            if target in frontier:
                return t
            t += 1
            bad = blocked(t)
            nxt = set()
            for r, c in frontier:
                for nr, nc in ((r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if (nr, nc) == goal or (nr, nc) == start:
                        if (nr, nc) not in bad:
                            nxt.add((nr, nc))
                    elif 1 <= nr <= H - 2 and 1 <= nc <= W - 2 and (nr, nc) not in bad:
                        nxt.add((nr, nc))
            frontier = nxt

    t1 = bfs(start, goal, 0)
    t2 = bfs(goal, start, t1)
    t3 = bfs(start, goal, t2)
    print("Part 1:", t1)
    print("Part 2:", t3)


if __name__ == "__main__":
    main()
