#!/usr/bin/env python3
"""AoC 2020 Day 22: Crab Combat."""
import sys
from collections import deque


def score(deck):
    return sum((len(deck) - i) * c for i, c in enumerate(deck))


def combat(p1, p2):
    p1, p2 = deque(p1), deque(p2)
    while p1 and p2:
        a, b = p1.popleft(), p2.popleft()
        if a > b:
            p1.extend([a, b])
        else:
            p2.extend([b, a])
    return p1 if p1 else p2


def recursive(p1, p2):
    p1, p2 = tuple(p1), tuple(p2)
    seen = set()
    while p1 and p2:
        key = (p1, p2)
        if key in seen:
            return 1, p1
        seen.add(key)
        a, b = p1[0], p2[0]
        r1, r2 = p1[1:], p2[1:]
        if len(r1) >= a and len(r2) >= b:
            winner, _ = recursive(r1[:a], r2[:b])
        else:
            winner = 1 if a > b else 2
        if winner == 1:
            p1 = r1 + (a, b)
            p2 = r2
        else:
            p1 = r1
            p2 = r2 + (b, a)
    return (1, p1) if p1 else (2, p2)


def main():
    blocks = open("input.txt").read().split("\n\n")
    decks = []
    for b in blocks:
        nums = [int(x) for x in b.splitlines()[1:] if x.strip()]
        if nums:
            decks.append(nums)
    p1, p2 = decks[0], decks[1]
    print("Part 1:", score(combat(p1, p2)))
    _, win = recursive(p1, p2)
    print("Part 2:", score(win))


if __name__ == "__main__":
    main()
