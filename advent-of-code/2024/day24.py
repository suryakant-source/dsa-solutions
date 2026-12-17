"""Advent of Code 2024, day 24."""

import sys
from pathlib import Path


def parse(text):
    head, tail = text.strip().split("\n\n")
    values = {}
    for line in head.strip().split("\n"):
        name, value = line.split(": ")
        values[name] = int(value)
    gates = []
    for line in tail.strip().split("\n"):
        if not line.strip():
            continue
        left, target = line.split(" -> ")
        a, op, b = left.split()
        gates.append((a, op, b, target))
    return values, gates


def part_one(values, gates):
    values = dict(values)
    pending = list(gates)
    while pending:
        progress = False
        rest = []
        for a, op, b, target in pending:
            if a in values and b in values:
                if op == "AND":
                    values[target] = values[a] & values[b]
                elif op == "OR":
                    values[target] = values[a] | values[b]
                else:
                    values[target] = values[a] ^ values[b]
                progress = True
            else:
                rest.append((a, op, b, target))
        pending = rest
        if not progress:
            break
    bits = sorted(name for name in values if name.startswith("z"))
    result = 0
    for i, name in enumerate(bits):
        if values[name]:
            result |= 1 << i
    return result


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    values, gates = parse(text)
    print("part 1:", part_one(values, gates))


if __name__ == "__main__":
    main()
