#!/usr/bin/env python3
"""AoC 2021 Day 6: Lanternfish."""
import sys


def simulate(fish, days):
    cnt = [0] * 9
    for f in fish:
        cnt[f] += 1
    for _ in range(days):
        new = cnt[0]
        cnt = cnt[1:] + [0]
        cnt[6] += new
        cnt[8] = new
    return sum(cnt)


def main():
    fish = [int(x) for x in open("input.txt").read().replace("\n", ",").split(",") if x.strip()]
    print("Part 1:", simulate(fish, 80))
    print("Part 2:", simulate(fish, 256))


if __name__ == "__main__":
    main()
