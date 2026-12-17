"""Advent of Code 2016 Day 13: A Maze of Twisty Little Cubicles."""

from collections import deque


def is_open(x, y, favourite):
    if x < 0 or y < 0:
        return False
    value = x * x + 3 * x + 2 * x * y + y + y * y + favourite
    return bin(value).count("1") % 2 == 0


def solve(text, target=(31, 39), reachable_limit=50):
    favourite = int(text.strip())
    start = (1, 1)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        d = dist[(x, y)]
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if (nx, ny) in dist or not is_open(nx, ny, favourite):
                continue
            dist[(nx, ny)] = d + 1
            queue.append((nx, ny))
    part1 = dist.get(target)
    part2 = sum(1 for d in dist.values() if d <= reachable_limit)
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
