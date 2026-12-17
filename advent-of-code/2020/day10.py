#!/usr/bin/env python3
"""AoC 2020 Day 10: Adapter Array."""
import sys


def main():
    nums = sorted(int(l) for l in open("input.txt").read().split() if l.strip())
    chain = [0] + nums + [nums[-1] + 3]
    d1 = sum(1 for a, b in zip(chain, chain[1:]) if b - a == 1)
    d3 = sum(1 for a, b in zip(chain, chain[1:]) if b - a == 3)
    print("Part 1:", d1 * d3)
    ways = [0] * len(chain)
    ways[0] = 1
    for i in range(1, len(chain)):
        for j in range(i):
            if chain[i] - chain[j] <= 3:
                ways[i] += ways[j]
    print("Part 2:", ways[-1])


if __name__ == "__main__":
    main()
