"""Advent of Code 2024, day 14."""

import re
import sys
from pathlib import Path


def parse(text):
    robots = []
    for line in text.strip().split("\n"):
        if line.strip():
            nums = [int(v) for v in re.findall(r"-?\d+", line)]
            robots.append((nums[0], nums[1], nums[2], nums[3]))
    return robots


def step(robots, width, height, times):
    out = []
    for x, y, vx, vy in robots:
        out.append(((x + vx * times) % width, (y + vy * times) % height, vx, vy))
    return out


def part_one(robots, width=101, height=103):
    final = step(robots, width, height, 100)
    quad = [0, 0, 0, 0]
    for x, y, _, _ in final:
        if x == width // 2 or y == height // 2:
            continue
        quad[(0 if x < width // 2 else 1) + (0 if y < height // 2 else 2)] += 1
    result = 1
    for q in quad:
        result *= q
    return result


def part_two(robots, width=101, height=103):
    for times in range(1, 20000):
        final = step(robots, width, height, times)
        positions = {(x, y) for x, y, _, _ in final}
        if len(positions) == len(robots):
            return times
    return -1


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    robots = parse(text)
    print("part 1:", part_one(robots))
    print("part 2:", part_two(robots))


if __name__ == "__main__":
    main()
