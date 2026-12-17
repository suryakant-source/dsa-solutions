"""Advent of Code 2026, day 11."""

import sys
from pathlib import Path


def run(lines, acc):
    for line in lines:
        line = line.strip()
        if not line:
            continue
        cond = None
        if " if " in line:
            line, cond = line.split(" if ")
        if cond:
            op, num = cond.replace("acc", "").split()
            limit = int(num)
            if op == "<" and not acc < limit:
                continue
            if op == ">" and not acc > limit:
                continue
        left, right = line.split(" = ")
        parts = right.split()
        if parts[0] == "acc":
            acc = acc + int(parts[2])
        else:
            acc = int(parts[0]) - acc
    return acc


def part_one(text, start=2026):
    return run(text.split("\n"), start)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))


if __name__ == "__main__":
    main()
