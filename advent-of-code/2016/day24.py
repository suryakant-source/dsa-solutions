"""Advent of Code 2016 Day 24: Air Duct Spelunking."""

from collections import deque
from itertools import permutations


def parse(text):
    grid = [line.rstrip("\n") for line in text.splitlines() if line.strip()]
    points = {}
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch.isdigit():
                points[int(ch)] = (x, y)
    return grid, points


def distances(grid, start):
    height = len(grid)
    width = len(grid[0])
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if not (0 <= nx < width and 0 <= ny < height):
                continue
            if grid[ny][nx] == "#" or (nx, ny) in dist:
                continue
            dist[(nx, ny)] = dist[(x, y)] + 1
            queue.append((nx, ny))
    return dist


def solve(text):
    grid, points = parse(text)
    labels = sorted(points)
    table = {}
    for label in labels:
        dist = distances(grid, points[label])
        for other in labels:
            if points[other] in dist:
                table[(label, other)] = dist[points[other]]
    others = labels[1:]
    part1 = None
    part2 = None
    for order in permutations(others):
        if any((order[i], order[i + 1]) not in table for i in range(len(order) - 1)):
            continue
        if (0, order[0]) not in table:
            continue
        total = table[(0, order[0])] + sum(table[(order[i], order[i + 1])]
                                           for i in range(len(order) - 1))
        if part1 is None or total < part1:
            part1 = total
        if (order[-1], 0) not in table:
            continue
        back = total + table[(order[-1], 0)]
        if part2 is None or back < part2:
            part2 = back
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
