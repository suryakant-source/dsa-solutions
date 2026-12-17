"""Advent of Code 2017 Day 11: Hex Ed."""

STEPS = {
    "n": (0, 1, -1),
    "ne": (1, 0, -1),
    "se": (1, -1, 0),
    "s": (0, -1, 1),
    "sw": (-1, 0, 1),
    "nw": (-1, 1, 0),
}


def distance(x, y, z):
    return (abs(x) + abs(y) + abs(z)) // 2


def solve(text):
    x = y = z = 0
    furthest = 0
    for step in text.replace("\n", "").split(","):
        step = step.strip()
        if not step:
            continue
        dx, dy, dz = STEPS[step]
        x += dx
        y += dy
        z += dz
        furthest = max(furthest, distance(x, y, z))
    return distance(x, y, z), furthest


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
