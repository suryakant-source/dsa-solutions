"""Advent of Code 2017 Day 3: Spiral Memory."""


def steps_to_port(n):
    if n == 1:
        return 0
    ring = 0
    while (2 * ring + 1) ** 2 < n:
        ring += 1
    d = (2 * ring + 1) ** 2 - n
    t = d % (2 * ring)
    return ring + abs(t - ring)


def first_larger_than(limit):
    values = {(0, 0): 1}
    x = y = 0
    direction = 0
    steps = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    run = 1
    while True:
        for _ in range(2):
            dx, dy = steps[direction % 4]
            for _ in range(run):
                x += dx
                y += dy
                total = 0
                for ox in (-1, 0, 1):
                    for oy in (-1, 0, 1):
                        if ox or oy:
                            total += values.get((x + ox, y + oy), 0)
                if total > limit:
                    return total
                values[(x, y)] = total
            direction += 1
        run += 1


def solve(text):
    n = int(text.strip())
    return steps_to_port(n), first_larger_than(n)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
