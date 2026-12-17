"""Advent of Code 2018 Day 22: Mode Maze."""

import heapq
import re

ROCKY, WET, NARROW = 0, 1, 2
NEITHER, TORCH, CLIMBING = 0, 1, 2
ALLOWED = {ROCKY: {TORCH, CLIMBING}, WET: {NEITHER, CLIMBING}, NARROW: {NEITHER, TORCH}}


def solve(text, depth_extra=0):
    numbers = [int(v) for v in re.findall(r"\d+", text)]
    depth, tx, ty = numbers[0], numbers[1], numbers[2]
    depth += depth_extra

    erosion = {}
    def erosion_level(x, y):
        if (x, y) in erosion:
            return erosion[(x, y)]
        if (x, y) == (0, 0) or (x, y) == (tx, ty):
            index = 0
        elif y == 0:
            index = x * 16807
        elif x == 0:
            index = y * 48271
        else:
            index = erosion_level(x - 1, y) * erosion_level(x, y - 1)
        value = (index + depth) % 20183
        erosion[(x, y)] = value
        return value

    part1 = 0
    for y in range(ty + 1):
        for x in range(tx + 1):
            part1 += erosion_level(x, y) % 3

    limit = 4 * (tx + ty) + 100
    start = (0, 0, TORCH)
    dist = {start: 0}
    queue = [(0, start)]
    while queue:
        time, state = heapq.heappop(queue)
        if dist.get(state, 1 << 60) < time:
            continue
        x, y, tool = state
        if (x, y) == (tx, ty) and tool == TORCH:
            return part1, time
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if not (0 <= nx <= tx + limit and 0 <= ny <= ty + limit):
                continue
            region = erosion_level(nx, ny) % 3
            if tool in ALLOWED[region]:
                candidate = (nx, ny, tool)
                if time + 1 < dist.get(candidate, 1 << 60):
                    dist[candidate] = time + 1
                    heapq.heappush(queue, (time + 1, candidate))
        for other in ALLOWED[erosion_level(x, y) % 3]:
            if other != tool:
                candidate = (x, y, other)
                if time + 7 < dist.get(candidate, 1 << 60):
                    dist[candidate] = time + 7
                    heapq.heappush(queue, (time + 7, candidate))
    return part1, None


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
