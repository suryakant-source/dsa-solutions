#!/usr/bin/env python3
"""AoC 2021 Day 7: The Treachery of Whales."""
import sys


def main():
    pos = [int(x) for x in open("input.txt").read().replace("\n", ",").split(",") if x.strip()]
    best1 = min(sum(abs(p - t) for p in pos) for t in range(min(pos), max(pos) + 1))
    best2 = min(sum(abs(p - t) * (abs(p - t) + 1) // 2 for p in pos)
                for t in range(min(pos), max(pos) + 1))
    print("Part 1:", best1)
    print("Part 2:", best2)


if __name__ == "__main__":
    main()
