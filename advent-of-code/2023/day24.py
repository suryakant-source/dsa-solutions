"""Advent of Code 2023, day 24."""

import sys
from fractions import Fraction
from pathlib import Path


def parse(text):
    stones = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        pos, vel = line.split(" @ ")
        stones.append(tuple(int(v) for v in pos.split(",")) + tuple(int(v) for v in vel.split(",")))
    return stones


def part_one(stones, low=200000000000000, high=400000000000000):
    total = 0
    for i in range(len(stones)):
        for j in range(i + 1, len(stones)):
            px, py, _, vx, vy, _ = stones[i]
            qx, qy, _, wx, wy, _ = stones[j]
            det = vx * wy - vy * wx
            if det == 0:
                continue
            dx, dy = qx - px, qy - py
            t = Fraction(dx * wy - dy * wx, det)
            s = Fraction(dx * vy - dy * vx, det)
            if t < 0 or s < 0:
                continue
            x = px + vx * t
            y = py + vy * t
            if low <= x <= high and low <= y <= high:
                total += 1
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    stones = parse(text)
    print("part 1:", part_one(stones))


if __name__ == "__main__":
    main()
