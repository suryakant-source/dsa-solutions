"""Advent of Code 2024, day 11."""

import sys
from collections import Counter
from pathlib import Path


def parse(text):
    return [int(v) for v in text.split()]


def blink(stones):
    out = Counter()
    for value, count in stones.items():
        if value == 0:
            out[1] += count
        elif len(str(value)) % 2 == 0:
            text = str(value)
            half = len(text) // 2
            out[int(text[:half])] += count
            out[int(text[half:])] += count
        else:
            out[value * 2024] += count
    return out


def simulate(stones, times):
    current = Counter(stones)
    for _ in range(times):
        current = blink(current)
    return sum(current.values())


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    stones = parse(text)
    print("part 1:", simulate(stones, 25))
    print("part 2:", simulate(stones, 75))


if __name__ == "__main__":
    main()
