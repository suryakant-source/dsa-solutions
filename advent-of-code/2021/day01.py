#!/usr/bin/env python3
"""AoC 2021 Day 1: Sonar Sweep."""
import sys


def main():
    depths = [int(l) for l in open("input.txt").read().split() if l.strip()]
    print("Part 1:", sum(1 for a, b in zip(depths, depths[1:]) if b > a))
    sums = [sum(depths[i:i + 3]) for i in range(len(depths) - 2)]
    print("Part 2:", sum(1 for a, b in zip(sums, sums[1:]) if b > a))


if __name__ == "__main__":
    main()
