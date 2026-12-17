#!/usr/bin/env python3
"""AoC 2021 Day 14: Extended Polymerization."""
import sys
from collections import Counter


def solve(template, rules, steps):
    pairs = Counter()
    for a, b in zip(template, template[1:]):
        pairs[a + b] += 1
    for _ in range(steps):
        nxt = Counter()
        for pair, n in pairs.items():
            ins = rules.get(pair)
            if ins is None:
                nxt[pair] += n
            else:
                nxt[pair[0] + ins] += n
                nxt[ins + pair[1]] += n
        pairs = nxt
    cnt = Counter()
    for pair, n in pairs.items():
        cnt[pair[0]] += n
        cnt[pair[1]] += n
    cnt[template[0]] += 1
    cnt[template[-1]] += 1
    vals = [v // 2 for v in cnt.values()]
    return max(vals) - min(vals)


def main():
    raw = open("input.txt").read().split("\n\n")
    template = raw[0].strip()
    rules = {}
    for line in raw[1].splitlines():
        if line.strip():
            a, b = line.split(" -> ")
            rules[a] = b.strip()
    print("Part 1:", solve(template, rules, 10))
    print("Part 2:", solve(template, rules, 40))


if __name__ == "__main__":
    main()
