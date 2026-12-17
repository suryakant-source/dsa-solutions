#!/usr/bin/env python3
"""AoC 2021 Day 17: Trick Shot."""
import re
import sys


def main():
    text = open("input.txt").read()
    x1, x2, y1, y2 = (int(v) for v in re.findall(r"-?\d+", text)[:4])

    def shoot(vx, vy):
        x = y = 0
        top = 0
        while True:
            x += vx
            y += vy
            top = max(top, y)
            if x1 <= x <= x2 and y1 <= y <= y2:
                return True, top
            if vx > 0:
                vx -= 1
            elif vx < 0:
                vx += 1
            vy -= 1
            if y < y1 or x > x2:
                return False, top

    best = 0
    count = 0
    for vx in range(0, x2 + 1):
        for vy in range(y1, 500):
            hit, top = shoot(vx, vy)
            if hit:
                count += 1
                best = max(best, top)
    print("Part 1:", best)
    print("Part 2:", count)


if __name__ == "__main__":
    main()
