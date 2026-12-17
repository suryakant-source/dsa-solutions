"""Advent of Code 2015 Day 12: JSAbacusFramework.io."""

import json


def total(obj, ignore_red):
    if isinstance(obj, bool):
        return 0
    if isinstance(obj, int):
        return obj
    if isinstance(obj, list):
        return sum(total(x, ignore_red) for x in obj)
    if isinstance(obj, dict):
        if ignore_red and "red" in obj.values():
            return 0
        return sum(total(v, ignore_red) for v in obj.values())
    return 0


def solve(text):
    doc = json.loads(text)
    return total(doc, False), total(doc, True)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
