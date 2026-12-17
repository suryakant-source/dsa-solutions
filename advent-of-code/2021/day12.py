#!/usr/bin/env python3
"""AoC 2021 Day 12: Passage Pathing."""
import sys
from collections import defaultdict


def main():
    adj = defaultdict(set)
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        a, b = line.strip().split("-")
        adj[a].add(b)
        adj[b].add(a)

    def count(twice_allowed):
        total = 0
        stack = [("start", frozenset(["start"]), False)]
        while stack:
            node, seen, used_twice = stack.pop()
            if node == "end":
                total += 1
                continue
            for nb in adj[node]:
                if nb == "start":
                    continue
                if nb.isupper():
                    stack.append((nb, seen, used_twice))
                elif nb not in seen:
                    stack.append((nb, seen | {nb}, used_twice))
                elif twice_allowed and not used_twice:
                    stack.append((nb, seen, True))
        return total

    print("Part 1:", count(False))
    print("Part 2:", count(True))


if __name__ == "__main__":
    main()
