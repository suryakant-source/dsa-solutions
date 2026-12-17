#!/usr/bin/env python3
"""AoC 2022 Day 5: Supply Stacks."""
import re
import sys


def parse(text):
    lines = text.split("\n")
    idx = None
    for i, line in enumerate(lines):
        if line.strip() and set(line.strip()) <= set("0123456789 ") and "1" in line:
            idx = i
            break
    if idx is None:
        raise SystemExit("no stack header")
    nstacks = len(lines[idx].split())
    stacks = [[] for _ in range(nstacks)]
    for line in lines[:idx]:
        for s in range(nstacks):
            pos = 1 + 4 * s
            if pos < len(line) and line[pos].strip():
                stacks[s].append(line[pos])
    for s in range(nstacks):
        stacks[s].reverse()  # bottom at index 0
    moves = []
    for line in lines[idx + 1:]:
        m = re.match(r"move (\d+) from (\d+) to (\d+)", line.strip())
        if m:
            moves.append(tuple(int(x) for x in m.groups()))
    return stacks, moves


def main():
    text = open("input.txt").read()
    stacks, moves = parse(text)
    s1 = [list(s) for s in stacks]
    s2 = [list(s) for s in stacks]
    for n, frm, to in moves:
        for _ in range(n):
            s1[to - 1].append(s1[frm - 1].pop())
        chunk = s2[frm - 1][-n:]
        del s2[frm - 1][-n:]
        s2[to - 1].extend(chunk)
    print("Part 1:", "".join(s[-1] for s in s1))
    print("Part 2:", "".join(s[-1] for s in s2))


if __name__ == "__main__":
    main()
