"""Advent of Code 2025, day 8."""

import sys
from pathlib import Path


def parse(text):
    points = []
    for line in text.strip().split("\n"):
        if line.strip():
            points.append(tuple(int(v) for v in line.split(",")))
    return points


def pairs(points):
    out = []
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            dx = points[i][0] - points[j][0]
            dy = points[i][1] - points[j][1]
            dz = points[i][2] - points[j][2]
            out.append((dx * dx + dy * dy + dz * dz, i, j))
    out.sort()
    return out


class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def part_one(points, limit=1000):
    dsu = DSU(len(points))
    for _, i, j in pairs(points)[:limit]:
        dsu.union(i, j)
    sizes = sorted((dsu.size[i] for i in range(len(points)) if dsu.find(i) == i), reverse=True)
    result = 1
    for s in sizes[:3]:
        result *= s
    return result


def part_two(points):
    dsu = DSU(len(points))
    remaining = len(points) - 1
    for _, i, j in pairs(points):
        if dsu.union(i, j):
            remaining -= 1
            if remaining == 0:
                return points[i][0] * points[j][0]
    return 0


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    points = parse(text)
    print("part 1:", part_one(points))
    print("part 2:", part_two(points))


if __name__ == "__main__":
    main()
