"""Advent of Code 2018 Day 11: Chronal Charge."""

SIZE = 300


def power(x, y, serial):
    rack = x + 10
    level = rack * y
    level += serial
    level *= rack
    return (level // 100) % 10 - 5


def solve(text, size=SIZE):
    serial = int(text.strip())
    grid = [[0] * (size + 1) for _ in range(size + 1)]
    for y in range(1, size + 1):
        for x in range(1, size + 1):
            grid[y][x] = power(x, y, serial)
    # 2D prefix sums
    prefix = [[0] * (size + 1) for _ in range(size + 1)]
    for y in range(1, size + 1):
        row_sum = 0
        for x in range(1, size + 1):
            row_sum += grid[y][x]
            prefix[y][x] = prefix[y - 1][x] + row_sum

    def square(x, y, s):
        return (prefix[y + s - 1][x + s - 1] - prefix[y - 1][x + s - 1]
                - prefix[y + s - 1][x - 1] + prefix[y - 1][x - 1])

    best1 = None
    best_any = None
    for s in range(1, size + 1):
        for y in range(1, size - s + 2):
            for x in range(1, size - s + 2):
                total = square(x, y, s)
                if s == 3 and (best1 is None or total > best1[0]):
                    best1 = (total, x, y)
                if best_any is None or total > best_any[0]:
                    best_any = (total, x, y, s)
    return "%d,%d" % (best1[1], best1[2]), "%d,%d,%d" % (best_any[1], best_any[2], best_any[3])


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
