#!/usr/bin/env python3
"""AoC 2021 Day 2: Dive!"""
import sys


def main():
    cmds = [l.split() for l in open("input.txt").read().splitlines() if l.strip()]
    h = d = 0
    for op, n in cmds:
        n = int(n)
        if op == "forward":
            h += n
        elif op == "down":
            d += n
        else:
            d -= n
    print("Part 1:", h * d)
    h = d = aim = 0
    for op, n in cmds:
        n = int(n)
        if op == "forward":
            h += n
            d += aim * n
        elif op == "down":
            aim += n
        else:
            aim -= n
    print("Part 2:", h * d)


if __name__ == "__main__":
    main()
