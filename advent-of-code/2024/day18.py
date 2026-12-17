"""Advent of Code 2024, day 18."""

import sys
from collections import deque
from pathlib import Path


def parse(text):
    return [tuple(int(v) for v in line.split(",")) for line in text.strip().split("\n") if line.strip()]


def shortest(blocked, size):
    start, goal = (0, 0), (size, size)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        if (x, y) == goal:
            return dist[(x, y)]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx <= size and 0 <= ny <= size and (nx, ny) not in blocked and (nx, ny) not in dist:
                dist[(nx, ny)] = dist[(x, y)] + 1
                queue.append((nx, ny))
    return -1


def part_one(bytes_list, size=70, count=1024):
    return shortest(set(bytes_list[:count]), size)


def part_two(bytes_list, size=70):
    blocked = set()
    for point in bytes_list:
        blocked.add(point)
        if shortest(blocked, size) == -1:
            return f"{point[0]},{point[1]}"
    return ""


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    data = parse(text)
    print("part 1:", part_one(data))
    print("part 2:", part_two(data))


if __name__ == "__main__":
    main()
