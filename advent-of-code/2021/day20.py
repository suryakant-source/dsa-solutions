#!/usr/bin/env python3
"""AoC 2021 Day 20: Trench Map."""
import sys


def enhance(algo, lit, bg, x0, x1, y0, y1):
    nx0, nx1, ny0, ny1 = x0 - 1, x1 + 1, y0 - 1, y1 + 1
    out = set()
    for y in range(ny0, ny1 + 1):
        for x in range(nx0, nx1 + 1):
            idx = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    xx, yy = x + dx, y + dy
                    if x0 <= xx <= x1 and y0 <= yy <= y1:
                        bit = 1 if (xx, yy) in lit else 0
                    else:
                        bit = bg
                    idx = idx * 2 + bit
            if algo[idx] == "#":
                out.add((x, y))
    newbg = 1 - bg if algo[0] == "#" else 0
    if out:
        bx0 = min(p[0] for p in out)
        bx1 = max(p[0] for p in out)
        by0 = min(p[1] for p in out)
        by1 = max(p[1] for p in out)
    else:
        bx0, bx1, by0, by1 = nx0, nx1, ny0, ny1
    return out, newbg, bx0, bx1, by0, by1


def main():
    blocks = open("input.txt").read().split("\n\n")
    algo = "".join(blocks[0].split())
    rows = [l.strip() for l in blocks[1].splitlines() if l.strip()]
    lit = set()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == "#":
                lit.add((x, y))
    state = (lit, 0, 0, len(rows[0]) - 1, 0, len(rows) - 1)
    for i in range(50):
        state = enhance(algo, *state)
        if i == 1:
            print("Part 1:", len(state[0]))
    print("Part 2:", len(state[0]))


if __name__ == "__main__":
    main()
