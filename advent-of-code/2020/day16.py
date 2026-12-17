#!/usr/bin/env python3
"""AoC 2020 Day 16: Ticket Translation."""
import re
import sys


def main():
    raw = open("input.txt").read()
    rules_part, rest = raw.split("your ticket:")
    rules = []
    for line in rules_part.splitlines():
        if not line.strip():
            continue
        name = line.split(":")[0].strip()
        nums = [int(v) for v in re.findall(r"\d+", line.split(":")[1])]
        rules.append((name, [(nums[0], nums[1]), (nums[2], nums[3])]))
    mine_part, nearby_part = rest.split("nearby tickets:")
    mine = [int(v) for v in re.findall(r"\d+", mine_part)]
    nearby = [[int(v) for v in l.split(",")] for l in nearby_part.splitlines() if l.strip()]

    def ok(v):
        return any(a <= v <= b for _, ranges in rules for a, b in ranges)

    print("Part 1:", sum(v for t in nearby for v in t if not ok(v)))
    valid = [t for t in nearby if all(ok(v) for v in t)]

    n = len(rules)
    cand = []
    for i in range(n):
        s = set()
        for name, ranges in rules:
            if all(any(a <= t[i] <= b for a, b in ranges) for t in valid):
                s.add(name)
        cand.append(s)
    order = [None] * n
    while any(c is None for c in order):
        for i, s in enumerate(cand):
            if order[i] is None and len(s) == 1:
                name = next(iter(s))
                order[i] = name
                for j in range(n):
                    cand[j].discard(name)
    prod = 1
    found = False
    for i, name in enumerate(order):
        if name.startswith("departure"):
            prod *= mine[i]
            found = True
    print("Part 2:", prod if found else "none")


if __name__ == "__main__":
    main()
