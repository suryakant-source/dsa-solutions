#!/usr/bin/env python3
"""AoC 2022 Day 13: Distress Signal."""
import functools
import json
import sys


def cmp(a, b):
    if isinstance(a, int) and isinstance(b, int):
        return (a > b) - (a < b)
    if isinstance(a, list) and isinstance(b, list):
        for x, y in zip(a, b):
            r = cmp(x, y)
            if r:
                return r
        return (len(a) > len(b)) - (len(a) < len(b))
    if isinstance(a, int):
        a = [a]
    else:
        b = [b]
    return cmp(a, b)


def main():
    text = open("input.txt").read()
    packets = []
    pairs = []
    for block in text.split("\n\n"):
        lines = [l for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        left, right = json.loads(lines[0]), json.loads(lines[1])
        pairs.append((left, right))
        packets.extend([left, right])
    p1 = sum(i + 1 for i, (l, r) in enumerate(pairs) if cmp(l, r) < 0)
    div = [[[2]], [[6]]]
    packets.extend(div)
    packets.sort(key=functools.cmp_to_key(cmp))
    p2 = (packets.index(div[0]) + 1) * (packets.index(div[1]) + 1)
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
