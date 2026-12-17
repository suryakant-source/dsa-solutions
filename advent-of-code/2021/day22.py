#!/usr/bin/env python3
"""AoC 2021 Day 22: Reactor Reboot."""
import re
import sys


def intersect(a, b):
    x1, x2 = max(a[0], b[0]), min(a[1], b[1])
    y1, y2 = max(a[2], b[2]), min(a[3], b[3])
    z1, z2 = max(a[4], b[4]), min(a[5], b[5])
    if x1 > x2 or y1 > y2 or z1 > z2:
        return None
    return (x1, x2, y1, y2, z1, z2)


def volume(b):
    return (b[1] - b[0] + 1) * (b[3] - b[2] + 1) * (b[5] - b[4] + 1)


def run(steps, limit=None):
    boxes = []
    for op, box in steps:
        if limit is not None:
            box = intersect(box, (-limit, limit, -limit, limit, -limit, limit))
            if box is None:
                continue
        adds = []
        for b, sign in boxes:
            inter = intersect(b, box)
            if inter:
                adds.append((inter, -sign))
        if op == "on":
            boxes.append((box, 1))
        boxes.extend(adds)
    return sum(sign * volume(b) for b, sign in boxes)


def main():
    steps = []
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        op = line.split()[0]
        nums = [int(v) for v in re.findall(r"-?\d+", line)]
        steps.append((op, (nums[0], nums[1], nums[2], nums[3], nums[4], nums[5])))
    print("Part 1:", run(steps, 50))
    print("Part 2:", run(steps))


if __name__ == "__main__":
    main()
