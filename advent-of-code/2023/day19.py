"""Advent of Code 2023, day 19."""

import sys
from pathlib import Path


def parse(text):
    head, tail = text.strip().split("\n\n")
    workflows = {}
    for line in head.strip().split("\n"):
        name, rest = line.split("{")
        rules = []
        for chunk in rest.rstrip("}").split(","):
            if ":" in chunk:
                cond, target = chunk.split(":")
                rules.append((cond[0], cond[1], int(cond[2:]), target))
            else:
                rules.append((None, None, None, chunk))
        workflows[name] = rules
    parts = []
    for line in tail.strip().split("\n"):
        line = line.strip()
        if not line:
            continue
        body = line.strip("{}")
        values = {}
        for item in body.split(","):
            key, value = item.split("=")
            values[key] = int(value)
        parts.append(values)
    return workflows, parts


def accepted(workflows, part):
    name = "in"
    while True:
        if name == "A":
            return True
        if name == "R":
            return False
        for field, op, value, target in workflows[name]:
            if field is None:
                name = target
                break
            current = part[field]
            if (op == ">" and current > value) or (op == "<" and current < value):
                name = target
                break


def part_one(workflows, parts):
    return sum(sum(part.values()) for part in parts if accepted(workflows, part))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    workflows, parts = parse(text)
    print("part 1:", part_one(workflows, parts))


if __name__ == "__main__":
    main()
