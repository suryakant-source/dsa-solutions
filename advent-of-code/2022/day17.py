#!/usr/bin/env python3
"""AoC 2022 Day 17: Pyroclastic Flow."""
import sys

SHAPES = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
    [(0, 0), (0, 1), (0, 2), (0, 3)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
]
WIDTH = 7
LOOK = 20


def tower(nrocks, jets):
    occ = set()
    top = 0          # one past the highest occupied y
    ri = ji = 0
    done = 0
    offset = 0       # height added by skipped cycles
    seen = {}
    jumped = False
    while done < nrocks:
        rows = []
        for y in range(top - 1, max(-1, top - LOOK), -1):
            m = 0
            for x in range(WIDTH):
                if (x, y) in occ:
                    m |= 1 << x
            rows.append(m)
        key = (ri, ji, tuple(rows))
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
            j = jets[ji]
            ji = (ji + 1) % len(jets)
            dx = 1 if j == ">" else -1
            if all(0 <= x0 + dx + px < WIDTH and (x0 + dx + px, y0 + py) not in occ for px, py in shape):
                x0 += dx
            if all(y0 - 1 + py >= 0 and (x0 + px, y0 - 1 + py) not in occ for px, py in shape):
                y0 -= 1
            else:
                break
        for px, py in shape:
            occ.add((x0 + px, y0 + py))
        top = max(top, y0 + max(py for _, py in shape) + 1)
        ri = (ri + 1) % len(SHAPES)
        done += 1
    return top + offset


def main():
    jets = open("input.txt").read().strip()
    print("Part 1:", tower(2022, jets))
    print("Part 2:", tower(1000000000000, jets))


if __name__ == "__main__":
    main()
