"""Advent of Code 2015 Day 14: Reindeer Olympics."""

import re


def parse(text):
    reindeer = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        nums = [int(x) for x in re.findall(r"-?\d+", line)]
        reindeer.append((line.split()[0], nums[0], nums[1], nums[2]))
    return reindeer


def solve(text, seconds=2503):
    reindeer = parse(text)
    n = len(reindeer)
    dist = [0] * n
    points = [0] * n
    for t in range(1, seconds + 1):
        for i, (_, speed, fly, rest) in enumerate(reindeer):
            if (t - 1) % (fly + rest) < fly:
                dist[i] += speed
        lead = max(dist)
        for i in range(n):
            if dist[i] == lead:
                points[i] += 1
    return max(dist), max(points)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
