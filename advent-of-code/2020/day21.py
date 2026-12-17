#!/usr/bin/env python3
"""AoC 2020 Day 21: Allergen Assessment."""
import re
import sys
from collections import Counter


def main():
    foods = []
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        m = re.match(r"(.*) \(contains (.*)\)", line.strip())
        ings = set(m.group(1).split())
        allergens = [a.strip() for a in m.group(2).split(",")]
        foods.append((ings, allergens))

    cand = {}
    for ings, allergens in foods:
        for a in allergens:
            cand[a] = cand[a] & ings if a in cand else set(ings)
    resolved = {}
    while len(resolved) < len(cand):
        for a, s in cand.items():
            if a in resolved:
                continue
            s -= set(resolved.values())
            if len(s) == 1:
                resolved[a] = next(iter(s))
    dangerous = set(resolved.values())
    cnt = Counter()
    for ings, _ in foods:
        for i in ings:
            cnt[i] += 1
    print("Part 1:", sum(n for i, n in cnt.items() if i not in dangerous))
    print("Part 2:", ",".join(resolved[a] for a in sorted(resolved)))


if __name__ == "__main__":
    main()
