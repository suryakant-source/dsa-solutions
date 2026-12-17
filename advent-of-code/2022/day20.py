#!/usr/bin/env python3
"""AoC 2022 Day 20: Grove Positioning System."""
import sys


def mix(values, rounds):
    n = len(values)
    arr = [(v, i) for i, v in enumerate(values)]
    targets = list(arr)
    for _ in range(rounds):
        for item in targets:
            pos = arr.index(item)
            arr.pop(pos)
            newpos = (pos + item[0]) % (n - 1)
            arr.insert(newpos, item)
    zero = next(i for i, (v, _) in enumerate(arr) if v == 0)
    return sum(arr[(zero + k) % n][0] for k in (1000, 2000, 3000))


def main():
    values = [int(l) for l in open("input.txt").read().split() if l.strip()]
    print("Part 1:", mix(values, 1))
    print("Part 2:", mix([v * 811589153 for v in values], 10))


if __name__ == "__main__":
    main()
