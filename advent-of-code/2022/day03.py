#!/usr/bin/env python3
"""AoC 2022 Day 3: Rucksack Reorganization."""
import sys


def prio(ch):
    if "a" <= ch <= "z":
        return ord(ch) - ord("a") + 1
    return ord(ch) - ord("A") + 27


def main():
    lines = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    p1 = 0
    for line in lines:
        h = len(line) // 2
        common = set(line[:h]) & set(line[h:])
        p1 += prio(common.pop())
    p2 = 0
    for i in range(0, len(lines) - 2, 3):
        common = set(lines[i]) & set(lines[i + 1]) & set(lines[i + 2])
        p2 += prio(common.pop())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
