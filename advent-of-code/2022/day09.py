#!/usr/bin/env python3
"""AoC 2022 Day 9: Rope Bridge."""
import sys


def move_tail(head, tail):
    hr, hc = head
    tr, tc = tail
    dr, dc = hr - tr, hc - tc
    if abs(dr) <= 1 and abs(dc) <= 1:
        return tail
    if dr != 0:
        tr += 1 if dr > 0 else -1
    if dc != 0:
        tc += 1 if dc > 0 else -1
    return (tr, tc)


def simulate(moves, nknots):
    knots = [(0, 0)] * nknots
    visited = {(0, 0)}
    d = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    for line in moves:
        line = line.strip()
        if not line:
            continue
        dr, dc = d[line[0]]
        for _ in range(int(line.split()[1])):
            knots[0] = (knots[0][0] + dr, knots[0][1] + dc)
            for i in range(1, nknots):
                knots[i] = move_tail(knots[i - 1], knots[i])
            visited.add(knots[-1])
    return len(visited)


def main():
    moves = open("input.txt").read().splitlines()
    print("Part 1:", simulate(moves, 2))
    print("Part 2:", simulate(moves, 10))


if __name__ == "__main__":
    main()
