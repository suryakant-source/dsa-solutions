#!/usr/bin/env python3
"""AoC 2020 Day 20: Jurassic Jigsaw."""
import math
import re
import sys

MONSTER = [
    "                  # ",
    "#    ##    ##    ###",
    " #  #  #  #  #  #   ",
]
MON = [(r, c) for r, row in enumerate(MONSTER) for c, ch in enumerate(row) if ch == "#"]


def rotate(g):
    n = len(g)
    return ["".join(g[n - 1 - c][r] for c in range(n)) for r in range(n)]


def orients(g):
    res = []
    cur = g
    for _ in range(4):
        res.append(cur)
        res.append([row[::-1] for row in cur])
        cur = rotate(cur)
    return res


def edges(g):
    return (g[0], "".join(r[-1] for r in g), g[-1], "".join(r[0] for r in g))


def assemble(tiles):
    ors = {tid: orients(g) for tid, g in tiles.items()}
    start = min(tiles)
    placed = {start: ((0, 0), ors[start][0])}
    grid_pos = {(0, 0): start}
    used = {start}
    queue = [start]

    def fits(pos, g):
        e = edges(g)
        for dr, dc, mine, theirs in ((0, 1, 1, 3), (0, -1, 3, 1), (1, 0, 2, 0), (-1, 0, 0, 2)):
            nb = (pos[0] + dr, pos[1] + dc)
            if nb in grid_pos:
                if edges(placed[grid_pos[nb]][1])[theirs] != e[mine]:
                    return False
        return True

    while queue:
        cur = queue.pop()
        (r, c), g = placed[cur]
        e = edges(g)
        for dr, dc, mine, theirs in ((0, 1, 1, 3), (0, -1, 3, 1), (1, 0, 2, 0), (-1, 0, 0, 2)):
            pos = (r + dr, c + dc)
            if pos in grid_pos:
                continue
            for tid in tiles:
                if tid in used:
                    continue
                hit = None
                for og in ors[tid]:
                    if edges(og)[theirs] == e[mine] and fits(pos, og):
                        hit = og
                        break
                if hit:
                    placed[tid] = (pos, hit)
                    grid_pos[pos] = tid
                    used.add(tid)
                    queue.append(tid)
                    break
    return placed


def monsters(img):
    H, W = len(img), len(img[0])
    hits = set()
    for r in range(H - 2):
        for c in range(W - 19):
            if all(img[r + dr][c + dc] == "#" for dr, dc in MON):
                hits |= {(r + dr, c + dc) for dr, dc in MON}
    return hits


def main():
    tiles = {}
    for block in open("input.txt").read().split("\n\n"):
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        tiles[int(re.search(r"\d+", lines[0]).group())] = lines[1:]
    placed = assemble(tiles)
    rows = [p[0][0] for p in placed.values()]
    cols = [p[0][1] for p in placed.values()]
    r0, c0 = min(rows), min(cols)
    size = int(round(math.sqrt(len(tiles))))
    corners = []
    for tid, ((r, c), _) in placed.items():
        if r in (r0, r0 + size - 1) and c in (c0, c0 + size - 1):
            corners.append(tid)
    prod = 1
    for t in corners:
        prod *= t
    print("Part 1:", prod)

    at = {p: g for p, g in placed.values()}
    ts = len(next(iter(tiles.values())))
    img = []
    for r in range(size):
        rows_img = ["" for _ in range(ts - 2)]
        for c in range(size):
            g = at[(r0 + r, c0 + c)]
            inner = [row[1:-1] for row in g[1:-1]]
            rows_img = [a + b for a, b in zip(rows_img, inner)]
        img.extend(rows_img)
    best = 0
    for o in orients(img):
        hits = monsters(o)
        if hits:
            total = sum(row.count("#") for row in o)
            best = max(best, total - len(hits))
    print("Part 2:", best)


if __name__ == "__main__":
    main()
