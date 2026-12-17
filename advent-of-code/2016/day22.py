"""Advent of Code 2016 Day 22: Grid Computing."""

import re
from collections import deque

PATTERN = re.compile(r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T\s+(\d+)%")


def parse(text):
    nodes = {}
    for line in text.splitlines():
        m = PATTERN.search(line)
        if m:
            x, y, size, used, avail, percent = (int(g) for g in m.groups())
            nodes[(x, y)] = (size, used, avail)
    return nodes


def solve(text):
    nodes = parse(text)
    items = list(nodes.items())
    part1 = 0
    for (pa, (_, used_a, _)) in items:
        if used_a == 0:
            continue
        for (pb, (_, _, avail_b)) in items:
            if pa != pb and used_a <= avail_b:
                part1 += 1

    goal = (max(x for x, y in nodes), min(y for x, y in nodes))
    empty = next(pos for pos, (_, used, _) in nodes.items() if used == 0)
    data = nodes[goal][1]
    capacity = nodes[empty][0]
    target = (goal[0] - 1, goal[1])
    dist = {empty: 0}
    queue = deque([empty])
    while queue:
        x, y = queue.popleft()
        if (x, y) == target:
            break
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nb = (x + dx, y + dy)
            if nb in nodes and nb not in dist and nodes[nb][1] <= capacity:
                dist[nb] = dist[(x, y)] + 1
                queue.append(nb)
    if target not in dist:
        return part1, None
    part2 = dist[target] + 5 * (goal[0] - 1) + 1
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
