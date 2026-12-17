#!/usr/bin/env python3
"""AoC 2020 Day 25: Combo Breaker (day 25 has a single part)."""
import sys

MOD = 20201227


def main():
    keys = [int(l) for l in open("input.txt").read().split() if l.strip()]
    loops = []
    for key in keys:
        v = 1
        n = 0
        while v != key:
            v = v * 7 % MOD
            n += 1
        loops.append(n)
    v = 1
    for _ in range(loops[0]):
        v = v * keys[1] % MOD
    print("Part 1:", v)


if __name__ == "__main__":
    main()
