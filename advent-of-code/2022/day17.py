#!/usr/bin/env python3
"""AoC 2022 Day 17: Pyroclastic Flow.

Part 1 simulates 2022 rocks. Part 2 simulates 10^12 rocks, so it detects a
repeating state and jumps ahead. The state signature is (next shape, next jet
index, column heights, the top LOOK rows). The column heights matter: two
states with identical top rows but a deep shaft in different columns are not
the same state, and treating them as one gives a height that is too high.
"""
import sys

SHAPES = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
    [(0, 0), (0, 1), (0, 2), (0, 3)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
]
WIDTH = 7
LOOK = 100


def tower(nrocks, jets):
    rowmask = {}                 # y -> bitmask of filled cells
    colh = [-1] * WIDTH          # highest filled y per column
    top = 0                      # one past the highest filled y
    ri = ji = 0
    done = 0
    offset = 0
    seen = {}
    jumped = False
    njets = len(jets)
    while done < nrocks:
        rows = tuple(rowmask.get(y, 0) for y in range(top - 1, max(-1, top - LOOK), -1))
        sky = tuple(h - top for h in colh)
        key = (ri, ji, sky, rows)
        if not jumped and key in seen:
            pi, ph = seen[key]
            cyc = done - pi
            if cyc > 0 and nrocks - done >= cyc:
                reps = (nrocks - done) // cyc
                offset += reps * (top - ph)
                done += reps * cyc
                jumped = True
                continue
        elif key not in seen:
            seen[key] = (done, top)
        shape = SHAPES[ri]
        x0, y0 = 2, top + 3
        while True:
            dx = 1 if jets[ji] == ">" else -1
            ji = ji + 1
            if ji == njets:
                ji = 0
            if all(0 <= x0 + dx + px < WIDTH and not (rowmask.get(y0 + py, 0) >> (x0 + dx + px)) & 1
                   for px, py in shape):
                x0 += dx
            if all(y0 - 1 + py >= 0 and not (rowmask.get(y0 - 1 + py, 0) >> (x0 + px)) & 1
                   for px, py in shape):
                y0 -= 1
            else:
                break
        for px, py in shape:
            y = y0 + py
            rowmask[y] = rowmask.get(y, 0) | (1 << (x0 + px))
            if y > colh[x0 + px]:
                colh[x0 + px] = y
        if y0 + max(py for _, py in shape) + 1 > top:
            top = y0 + max(py for _, py in shape) + 1
        ri += 1
        if ri == len(SHAPES):
            ri = 0
        done += 1
    return top + offset


def main():
    jets = open("input.txt").read().strip()
    print("Part 1:", tower(2022, jets))
    print("Part 2:", tower(1000000000000, jets))


if __name__ == "__main__":
    main()
