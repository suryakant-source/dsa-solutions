#!/usr/bin/env python3
"""AoC 2022 Day 15: Beacon Exclusion Zone.

Row and search limit are picked from the input: the worked example uses
y=10 and a limit of 20, the real puzzle uses y=2000000 and 4000000.
"""
import re
import sys


def main():
    sensors = []
    beacons = set()
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        nums = [int(v) for v in re.findall(r"-?\d+", line)]
        sx, sy, bx, by = nums
        sensors.append((sx, sy, abs(sx - bx) + abs(sy - by)))
        beacons.add((bx, by))
    biggest = max(max(abs(v) for v in s) for s in sensors)
    row, limit = (10, 20) if biggest <= 100 else (2000000, 4000000)

    spans = []
    for sx, sy, d in sensors:
        rem = d - abs(row - sy)
        if rem >= 0:
            spans.append((sx - rem, sx + rem))
    spans.sort()
    merged = []
    for a, b in spans:
        if merged and a <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    covered = sum(b - a + 1 for a, b in merged)
    covered -= sum(1 for (bx, by) in beacons if by == row and any(a <= bx <= b for a, b in merged))
    print("Part 1:", covered)

    us = set()
    vs = set()
    for sx, sy, d in sensors:
        us.add(sx + sy + d + 1)
        us.add(sx + sy - d - 1)
        vs.add(sx - sy + d + 1)
        vs.add(sx - sy - d - 1)
    found = None
    for u in us:
        for v in vs:
            if (u + v) % 2:
                continue
            x, y = (u + v) // 2, (u - v) // 2
            if not (0 <= x <= limit and 0 <= y <= limit):
                continue
            if all(max(abs((x + y) - (sx + sy)), abs((x - y) - (sx - sy))) > d for sx, sy, d in sensors):
                found = (x, y)
                break
        if found:
            break
    print("Part 2:", found[0] * 4000000 + found[1])


if __name__ == "__main__":
    main()
