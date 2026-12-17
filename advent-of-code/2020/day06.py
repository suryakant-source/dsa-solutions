#!/usr/bin/env python3
"""AoC 2020 Day 6: Custom Customs."""
import sys


def main():
    blocks = open("input.txt").read().split("\n\n")
    groups = [[set(p) for p in b.split()] for b in blocks if b.strip()]
    print("Part 1:", sum(len(set().union(*g)) for g in groups))
    print("Part 2:", sum(len(set.intersection(*g)) for g in groups))


if __name__ == "__main__":
    main()
