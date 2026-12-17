"""Advent of Code 2025, day 12."""

import re
import sys
from pathlib import Path


def parse(text):
    shapes = {}
    regions = []
    current = None
    for line in text.split("\n"):
        line = line.rstrip()
        if not line.strip():
            continue
        m = re.match(r"^(\d+):$", line.strip())
        if m:
            current = int(m.group(1))
            shapes[current] = 0
            continue
        m = re.match(r"^(\d+)x(\d+):\s*(.*)$", line.strip())
        if m:
            width, height = int(m.group(1)), int(m.group(2))
            counts = [int(v) for v in m.group(3).split()]
            regions.append((width, height, counts))
            current = None
            continue
        if current is not None:
            shapes[current] += line.count("#")
    return shapes, regions


def fits(shapes, region):
    width, height, counts = region
    needed = sum(counts[i] * shapes[i] for i in range(len(counts)))
    return needed <= width * height


def part_one(shapes, regions):
    return sum(1 for region in regions if fits(shapes, region))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    shapes, regions = parse(text)
    print("part 1:", part_one(shapes, regions))


if __name__ == "__main__":
    main()
