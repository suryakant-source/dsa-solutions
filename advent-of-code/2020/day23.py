#!/usr/bin/env python3
"""AoC 2020 Day 23: Crab Cups."""
import sys


def play(cups, total, moves):
    nxt = [0] * (total + 1)
    for i in range(1, total + 1):
        nxt[i] = i + 1 if i < total else 1
    for a, b in zip(cups, cups[1:]):
        nxt[a] = b
    if len(cups) < total:
        nxt[cups[-1]] = len(cups) + 1
        nxt[total] = cups[0]
    else:
        nxt[cups[-1]] = cups[0]
    cur = cups[0]
    for _ in range(moves):
        a = nxt[cur]
        b = nxt[a]
        c = nxt[b]
        dest = cur - 1 if cur > 1 else total
        while dest == a or dest == b or dest == c:
            dest = dest - 1 if dest > 1 else total
        nxt[cur] = nxt[c]
        nxt[c] = nxt[dest]
        nxt[dest] = a
        cur = nxt[cur]
    return nxt


def main():
    s = open("input.txt").read().strip()
    cups = [int(ch) for ch in s]
    nxt = play(cups, len(cups), 100)
    out = []
    c = nxt[1]
    while c != 1:
        out.append(str(c))
        c = nxt[c]
    print("Part 1:", "".join(out))
    nxt = play(cups, 1000000, 10000000)
    a = nxt[1]
    print("Part 2:", a * nxt[a])


if __name__ == "__main__":
    main()
