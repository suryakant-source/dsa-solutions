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


def part_two(workflows):
    total = 0
    stack = [("in", {k: (1, 4000) for k in "xmas"})]
    while stack:
        name, ranges = stack.pop()
        if name == "A":
            product = 1
            for lo, hi in ranges.values():
                product *= hi - lo + 1
            total += product
            continue
        if name == "R":
            continue
        cur = dict(ranges)
        for field, op, value, target in workflows[name]:
            if field is None:
                stack.append((target, cur))
                break
            lo, hi = cur[field]
            if op == ">":
                if hi > value:
                    branch = dict(cur)
                    branch[field] = (max(lo, value + 1), hi)
                    stack.append((target, branch))
                cur = dict(cur)
                cur[field] = (lo, min(hi, value))
            else:
                if lo < value:
                    branch = dict(cur)
                    branch[field] = (lo, min(hi, value - 1))
                    stack.append((target, branch))
                cur = dict(cur)
                cur[field] = (max(lo, value), hi)
            if cur[field][0] > cur[field][1]:
                break
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    workflows, parts = parse(text)
    print("part 1:", part_one(workflows, parts))
    print("part 2:", part_two(workflows))


if __name__ == "__main__":
    main()
