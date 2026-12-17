"""Advent of Code 2025, day 1."""

import sys
from pathlib import Path


def parse(text):
    moves = []
    for line in text.strip().split("\n"):
        line = line.strip()
        if line:
            moves.append((line[0], int(line[1:])))
    return moves


def part_one(moves):
    pos = 50
    hits = 0
    for direction, dist in moves:
        pos = (pos + dist) % 100 if direction == "R" else (pos - dist) % 100
        if pos == 0:
            hits += 1
    return hits


def part_two(moves):
    pos = 50
    hits = 0
    for direction, dist in moves:
        step = 1 if direction == "R" else -1
        for _ in range(dist):
            pos = (pos + step) % 100
            if pos == 0:
                hits += 1
    return hits


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    moves = parse(text)
    print("part 1:", part_one(moves))
    print("part 2:", part_two(moves))


if __name__ == "__main__":
    main()
