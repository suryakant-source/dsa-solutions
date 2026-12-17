"""Advent of Code 2024, day 22."""

import sys
from collections import defaultdict
from pathlib import Path


def parse(text):
    return [int(v) for v in text.split()]


def step(value):
    value = (value ^ (value * 64)) % 16777216
    value = (value ^ (value // 32)) % 16777216
    value = (value ^ (value * 2048)) % 16777216
    return value


def part_one(numbers):
    total = 0
    for number in numbers:
        value = number
        for _ in range(2000):
            value = step(value)
        total += value
    return total


def part_two(numbers):
    totals = defaultdict(int)
    for number in numbers:
        value = number
        prices = []
        for _ in range(2001):
            prices.append(value % 10)
            value = step(value)
        seen = set()
        for i in range(len(prices) - 4):
            window = tuple(prices[i + j + 1] - prices[i + j] for j in range(4))
            if window in seen:
                continue
            seen.add(window)
            totals[window] += prices[i + 4]
    return max(totals.values())


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    numbers = parse(text)
    print("part 1:", part_one(numbers))
    print("part 2:", part_two(numbers))


if __name__ == "__main__":
    main()
