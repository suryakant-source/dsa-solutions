#!/usr/bin/env python3
"""AoC 2021 Day 18: Snailfish."""
import sys


def parse(s):
    vals, depths = [], []
    depth = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        elif ch.isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            vals.append(int(s[i:j]))
            depths.append(depth)
            i = j
            continue
        i += 1
    return vals, depths


def reduce(vals, depths):
    while True:
        idx = None
        for i, d in enumerate(depths):
            if d > 4:
                idx = i
                break
        if idx is not None:
            if idx > 0:
                vals[idx - 1] += vals[idx]
            if idx + 2 < len(vals):
                vals[idx + 2] += vals[idx + 1]
            nd = depths[idx] - 1
            vals[idx:idx + 2] = [0]
            depths[idx:idx + 2] = [nd]
            continue
        idx = None
        for i, v in enumerate(vals):
            if v >= 10:
                idx = i
                break
        if idx is not None:
            v, d = vals[idx], depths[idx]
            vals[idx:idx + 1] = [v // 2, v - v // 2]
            depths[idx:idx + 1] = [d + 1, d + 1]
            continue
        return vals, depths


def add(a, b):
    vals = a[0] + b[0]
    depths = [d + 1 for d in a[1]] + [d + 1 for d in b[1]]
    return reduce(vals, depths)


def magnitude(vals, depths):
    stack = []
    for v, d in zip(vals, depths):
        stack.append([v, d])
        while len(stack) >= 2 and stack[-1][1] == stack[-2][1]:
            b = stack.pop()
            a = stack.pop()
            stack.append([3 * a[0] + 2 * b[0], a[1] - 1])
    return stack[0][0]


def main():
    nums = [parse(l.strip()) for l in open("input.txt").read().splitlines() if l.strip()]
    total = nums[0]
    for n in nums[1:]:
        total = add(total, n)
    print("Part 1:", magnitude(*total))
    best = 0
    for i in range(len(nums)):
        for j in range(len(nums)):
            if i != j:
                best = max(best, magnitude(*add(nums[i], nums[j])))
    print("Part 2:", best)


if __name__ == "__main__":
    main()
