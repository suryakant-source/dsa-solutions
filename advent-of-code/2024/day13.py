"""Advent of Code 2024, day 13."""

import re
import sys
from pathlib import Path


def parse(text):
    machines = []
    for block in text.strip().split("\n\n"):
        nums = [int(v) for v in re.findall(r"\d+", block)]
        if len(nums) == 6:
            machines.append(tuple(nums))
    return machines


def solve(machines, offset=0):
    total = 0
    for ax, ay, bx, by, px, py in machines:
        px += offset
        py += offset
        det = ax * by - ay * bx
        if det == 0:
            continue
        na = (px * by - py * bx) / det
        nb = (ax * py - ay * px) / det
        if na == int(na) and nb == int(nb):
            total += int(na) * 3 + int(nb)
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    machines = parse(text)
    print("part 1:", solve(machines))
    print("part 2:", solve(machines, 10000000000000))


if __name__ == "__main__":
    main()
