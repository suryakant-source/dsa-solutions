"""Advent of Code 2023, day 9."""

import sys
from pathlib import Path


def parse(text):
    return [[int(x) for x in line.split()] for line in text.split("\n") if line.strip()]


def next_value(history):
    layers = [history]
    while any(v != 0 for v in layers[-1]):
        last = layers[-1]
        layers.append([last[i + 1] - last[i] for i in range(len(last) - 1)])
    value = 0
    for layer in reversed(layers):
        value = layer[-1] + value
    return value


def previous_value(history):
    layers = [history]
    while any(v != 0 for v in layers[-1]):
        last = layers[-1]
        layers.append([last[i + 1] - last[i] for i in range(len(last) - 1)])
    value = 0
    for layer in reversed(layers):
        value = layer[0] - value
    return value


def part_two(histories):
    return sum(previous_value(h) for h in histories)


def part_one(histories):
    return sum(next_value(h) for h in histories)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    histories = parse(text)
    print("part 1:", part_one(histories))
    print("part 2:", part_two(histories))


if __name__ == "__main__":
    main()
