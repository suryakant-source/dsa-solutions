"""Advent of Code 2023, day 8."""

import sys
from pathlib import Path


def parse(text):
    head, tail = text.strip().split("\n\n")
    moves = head.strip()
    nodes = {}
    for line in tail.strip().split("\n"):
        if not line.strip():
            continue
        name, rest = line.split(" = ")
        left, right = rest.strip("()").split(", ")
        nodes[name] = (left, right)
    return moves, nodes


def part_one(moves, nodes):
    current = "AAA"
    steps = 0
    while current != "ZZZ":
        move = moves[steps % len(moves)]
        current = nodes[current][0 if move == "L" else 1]
        steps += 1
    return steps


def steps_to_z(moves, nodes, start):
    current = start
    steps = 0
    while not current.endswith("Z"):
        move = moves[steps % len(moves)]
        current = nodes[current][0 if move == "L" else 1]
        steps += 1
    return steps


def part_two(moves, nodes):
    from math import gcd

    total = 1
    for start in [name for name in nodes if name.endswith("A")]:
        step = steps_to_z(moves, nodes, start)
        total = total * step // gcd(total, step)
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    moves, nodes = parse(text)
    print("part 1:", part_one(moves, nodes))
    print("part 2:", part_two(moves, nodes))


if __name__ == "__main__":
    main()
