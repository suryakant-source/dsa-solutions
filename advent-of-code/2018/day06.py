"""Advent of Code 2018 Day 6: Chronal Coordinates."""


def solve(text, limit=10000):
    points = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        x, y = (int(v) for v in line.split(","))
        points.append((x, y))
    min_x = min(p[0] for p in points) - 1
    max_x = max(p[0] for p in points) + 1
    min_y = min(p[1] for p in points) - 1
    max_y = max(p[1] for p in points) + 1

    areas = [0] * len(points)
    infinite = set()
    part2 = 0
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            best = None
            best_index = -1
            tie = False
            total = 0
            for i, (px, py) in enumerate(points):
                d = abs(px - x) + abs(py - y)
                total += d
                if best is None or d < best:
                    best = d
                    best_index = i
                    tie = False
                elif d == best:
                    tie = True
            if total < limit:
                part2 += 1
            if not tie:
                areas[best_index] += 1
                if x in (min_x, max_x) or y in (min_y, max_y):
                    infinite.add(best_index)
    part1 = max(areas[i] for i in range(len(points)) if i not in infinite)
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
