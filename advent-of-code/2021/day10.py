#!/usr/bin/env python3
"""AoC 2021 Day 10: Syntax Scoring."""
import sys

PAIRS = {")": "(", "]": "[", "}": "{", ">": "<"}
SCORE1 = {")": 3, "]": 57, "}": 1197, ">": 25137}
SCORE2 = {")": 1, "]": 2, "}": 3, ">": 4}
OPEN = {"(": ")", "[": "]", "{": "}", "<": ">"}


def main():
    p1 = 0
    scores = []
    for line in open("input.txt").read().splitlines():
        line = line.strip()
        if not line:
            continue
        stack = []
        bad = None
        for ch in line:
            if ch in OPEN:
                stack.append(ch)
            elif not stack or stack[-1] != PAIRS[ch]:
                bad = ch
                break
            else:
                stack.pop()
        if bad:
            p1 += SCORE1[bad]
            continue
        total = 0
        for ch in reversed(stack):
            total = total * 5 + SCORE2[OPEN[ch]]
        scores.append(total)
    scores.sort()
    print("Part 1:", p1)
    print("Part 2:", scores[len(scores) // 2])


if __name__ == "__main__":
    main()
