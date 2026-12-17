#!/usr/bin/env python3
"""AoC 2020 Day 7: Handy Haversacks."""
import re
import sys
from collections import defaultdict


def main():
    inside = {}
    for line in open("input.txt").read().splitlines():
        line = line.strip()
        if not line:
            continue
        color, rest = line.split(" bags contain ")
        bags = re.findall(r"(\d+) ([a-z ]+?) bags?", rest)
        inside[color] = [(int(n), c) for n, c in bags]

    containers = defaultdict(set)
    for outer, contents in inside.items():
        for _, c in contents:
            containers[c].add(outer)
    seen = set()
    stack = ["shiny gold"]
    while stack:
        cur = stack.pop()
        for outer in containers[cur]:
            if outer not in seen:
                seen.add(outer)
                stack.append(outer)
    print("Part 1:", len(seen))

    def count(color):
        return sum(n + n * count(c) for n, c in inside.get(color, []))

    print("Part 2:", count("shiny gold"))


if __name__ == "__main__":
    main()
