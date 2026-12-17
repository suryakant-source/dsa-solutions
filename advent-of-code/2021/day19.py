#!/usr/bin/env python3
"""AoC 2021 Day 19: Beacon Scanner."""
import itertools
import sys
from collections import deque


def rotation_matrices():
    mats = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            m = [[0, 0, 0] for _ in range(3)]
            for i in range(3):
                m[i][perm[i]] = signs[i]
            det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                   - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                   + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
            if det == 1:
                mats.append(m)
    return mats


def apply(m, p):
    return (m[0][0] * p[0] + m[0][1] * p[1] + m[0][2] * p[2],
            m[1][0] * p[0] + m[1][1] * p[1] + m[1][2] * p[2],
            m[2][0] * p[0] + m[2][1] * p[1] + m[2][2] * p[2])


def main():
    scanners = []
    for block in open("input.txt").read().split("\n\n"):
        pts = []
        for line in block.splitlines():
            line = line.strip()
            if not line or line.startswith("---"):
                continue
            pts.append(tuple(int(v) for v in line.split(",")))
        if pts:
            scanners.append(pts)
    mats = rotation_matrices()
    n = len(scanners)
    placed = {0: (tuple((0, 0, 0)), set(scanners[0]), tuple(tuple(row) for row in [[1, 0, 0], [0, 1, 0], [0, 0, 1]]))}
    positions = {0: (0, 0, 0)}
    beacons = set(scanners[0])
    queue = deque([0])
    remaining = set(range(1, n))
    while remaining and queue:
        i = queue.popleft()
        known = placed[i][1]
        for j in list(remaining):
            found = None
            for m in mats:
                rotated = [apply(m, p) for p in scanners[j]]
                for a in known:
                    for b in rotated:
                        off = (a[0] - b[0], a[1] - b[1], a[2] - b[2])
                        cnt = 0
                        for rb in rotated:
                            if (rb[0] + off[0], rb[1] + off[1], rb[2] + off[2]) in known:
                                cnt += 1
                                if cnt >= 12:
                                    break
                        if cnt >= 12:
                            found = (off, {(rb[0] + off[0], rb[1] + off[1], rb[2] + off[2]) for rb in rotated})
                            break
                    if found:
                        break
                if found:
                    break
            if found:
                positions[j] = found[0]
                placed[j] = (found[0], found[1], None)
                beacons |= found[1]
                remaining.discard(j)
                queue.append(j)
    print("Part 1:", len(beacons))
    best = 0
    pts = list(positions.values())
    for a, b in itertools.combinations(pts, 2):
        best = max(best, abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2]))
    print("Part 2:", best)


if __name__ == "__main__":
    main()
