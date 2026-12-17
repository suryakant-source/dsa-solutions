"""Advent of Code 2018 Day 10: The Stars Align."""

import re


def parse(text):
    points = []
    for line in text.splitlines():
        nums = [int(v) for v in re.findall(r"-?\d+", line)]
        if len(nums) == 4:
            points.append(nums)
    return points


def bounds(points, time):
    xs = [p[0] + p[2] * time for p in points]
    ys = [p[1] + p[3] * time for p in points]
    return min(xs), max(xs), min(ys), max(ys)


def solve(text):
    points = parse(text)
    best_time = 0
    best_area = None
    for time in range(0, 20000):
        min_x, max_x, min_y, max_y = bounds(points, time)
        area = (max_x - min_x) * (max_y - min_y)
        if best_area is None or area < best_area:
            best_area = area
            best_time = time
        elif area > best_area and time > best_time + 2:
            break
    min_x, max_x, min_y, max_y = bounds(points, best_time)
    grid = [["."] * (max_x - min_x + 1) for _ in range(max_y - min_y + 1)]
    for x, y, dx, dy in points:
        grid[y + dy * best_time - min_y][x + dx * best_time - min_x] = "#"
    return "\n" + "\n".join("".join(row) for row in grid), best_time


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:")
    print(p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
