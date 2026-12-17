"""Advent of Code 2017 Day 13: Packet Scanners."""

import re


def parse(text):
    layers = {}
    for line in text.splitlines():
        m = re.match(r"(\d+): (\d+)", line.strip())
        if m:
            layers[int(m.group(1))] = int(m.group(2))
    return layers


def caught(layers, delay):
    for depth, size in layers.items():
        period = 2 * (size - 1)
        if period and (depth + delay) % period == 0:
            return True
    return False


def solve(text):
    layers = parse(text)
    part1 = sum(depth * size for depth, size in layers.items()
                if size > 1 and depth % (2 * (size - 1)) == 0)
    delay = 0
    while True:
        if not caught(layers, delay):
            break
        delay += 1
    return part1, delay


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
