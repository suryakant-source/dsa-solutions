"""Advent of Code 2017 Day 14: Disk Defragmentation."""

from collections import deque


def knot_hash(text):
    lengths = [ord(c) for c in text] + [17, 31, 73, 47, 23]
    values = list(range(256))
    position = skip = 0
    for _ in range(64):
        for length in lengths:
            for i in range(length // 2):
                a = (position + i) % 256
                b = (position + length - 1 - i) % 256
                values[a], values[b] = values[b], values[a]
            position = (position + length + skip) % 256
            skip += 1
    out = []
    for i in range(0, 256, 16):
        x = 0
        for v in values[i:i + 16]:
            x ^= v
        out.append("%02x" % x)
    return "".join(out)


def solve(text, size=128):
    key = text.strip()
    grid = []
    for row in range(size):
        bits = bin(int(knot_hash("%s-%d" % (key, row)), 16))[2:].zfill(128)
        grid.append(bits)
    part1 = sum(row.count("1") for row in grid)

    seen = set()
    regions = 0
    for y in range(size):
        for x in range(size):
            if grid[y][x] == "1" and (x, y) not in seen:
                regions += 1
                queue = deque([(x, y)])
                seen.add((x, y))
                while queue:
                    cx, cy = queue.popleft()
                    for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                        nx, ny = cx + dx, cy + dy
                        if (0 <= nx < size and 0 <= ny < size
                                and grid[ny][nx] == "1" and (nx, ny) not in seen):
                            seen.add((nx, ny))
                            queue.append((nx, ny))
    return part1, regions


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
