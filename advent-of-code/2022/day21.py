#!/usr/bin/env python3
"""AoC 2022 Day 21: Monkey Math."""
import sys
from fractions import Fraction


def main():
    jobs = {}
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        name, rest = line.split(": ")
        parts = rest.split()
        jobs[name] = parts

    def value(name, memo={}):
        if name in memo:
            return memo[name]
        parts = jobs[name]
        if len(parts) == 1:
            v = Fraction(int(parts[0]))
        else:
            a, op, b = parts
            x, y = value(a), value(b)
            if op == "+":
                v = x + y
            elif op == "-":
                v = x - y
            elif op == "*":
                v = x * y
            else:
                v = x / y
        memo[name] = v
        return v

    root = jobs["root"]
    print("Part 1:", int(value(root[0]) + value(root[2])) if root[1] == "+" else int(value(root[0])))

    def has_humn(name, memo={}):
        if name in memo:
            return memo[name]
        parts = jobs[name]
        if len(parts) == 1:
            r = name == "humn"
        else:
            r = has_humn(parts[0]) or has_humn(parts[2])
        memo[name] = r
        return r

    a, _, b = root
    target = value(b) if has_humn(a) else value(a)
    node = a if has_humn(a) else b
    while node != "humn":
        x, op, y = jobs[node]
        if has_humn(x):
            other = value(y)
            if op == "+":
                target = target - other
            elif op == "-":
                target = target + other
            elif op == "*":
                target = target / other
            else:
                target = target * other
            node = x
        else:
            other = value(x)
            if op == "+":
                target = target - other
            elif op == "-":
                target = other - target
            elif op == "*":
                target = target / other
            else:
                target = other / target
            node = y
    assert target.denominator == 1
    print("Part 2:", int(target))


if __name__ == "__main__":
    main()
