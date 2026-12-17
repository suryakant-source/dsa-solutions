"""Advent of Code 2025, day 9."""

import sys
from pathlib import Path


def parse(text):
    points = []
    for line in text.strip().split("\n"):
        if line.strip():
            x, y = line.split(",")
            points.append((int(x), int(y)))
    return points


def part_one(points):
    best = 0
    for i in range(len(points)):
        x1, y1 = points[i]
        for j in range(i + 1, len(points)):
            x2, y2 = points[j]
            best = max(best, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))
    return best


def edges(points):
    vertical = []
    horizontal = []
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        if x1 == x2:
            vertical.append((x1, min(y1, y2), max(y1, y2)))
        else:
            horizontal.append((y1, min(x1, x2), max(x1, x2)))
    return vertical, horizontal


def inside(px2, py2, vertical):
    """Ray cast to the left in doubled coordinates; px2, py2 are 2*x, 2*y."""
    crossings = 0
    for x, ylo, yhi in vertical:
        X = 2 * x
        if X < px2:
            a, b = 2 * ylo, 2 * yhi
            if a <= py2 < b or b <= py2 < a:
                crossings += 1
    return crossings % 2 == 1


def part_two(points):
    vertical, horizontal = edges(points)
    n = len(points)
    candidates = []
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
            candidates.append((area, x1, y1, x2, y2))
    candidates.sort(reverse=True)
    for area, x1, y1, x2, y2 in candidates:
        xlo, xhi = min(x1, x2), max(x1, x2)
        ylo, yhi = min(y1, y2), max(y1, y2)
        blocked = False
        for x, a, b in vertical:
            if xlo < x < xhi and max(a, ylo) < min(b, yhi):
                blocked = True
                break
        if blocked:
            continue
        for y, a, b in horizontal:
            if ylo < y < yhi and max(a, xlo) < min(b, xhi):
                blocked = True
                break
        if blocked:
            continue
        if inside(xlo + xhi, ylo + yhi, vertical):
            return area
    return 0


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    points = parse(text)
    print("part 1:", part_one(points))
    print("part 2:", part_two(points))


if __name__ == "__main__":
    main()
