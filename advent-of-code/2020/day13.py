#!/usr/bin/env python3
"""AoC 2020 Day 13: Shuttle Search."""
import sys


def main():
    lines = [l for l in open("input.txt").read().splitlines() if l.strip()]
    t = int(lines[0])
    buses = lines[1].split(",")
    best = None
    for b in buses:
        if b == "x":
            continue
        b = int(b)
        wait = (-t) % b
        if best is None or wait < best[0]:
            best = (wait, b)
    print("Part 1:", best[0] * best[1])

    t0 = 0
    step = 1
    for i, b in enumerate(buses):
        if b == "x":
            continue
        b = int(b)
        while (t0 + i) % b != 0:
            t0 += step
        step *= b
    print("Part 2:", t0)


if __name__ == "__main__":
    main()
