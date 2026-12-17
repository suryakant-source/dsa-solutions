"""Advent of Code 2017 Day 22: Sporifica Virus."""


def solve(text, bursts1=10000, bursts2=10000000):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    size = len(lines)
    infected = set()
    for y, row in enumerate(lines):
        for x, ch in enumerate(row):
            if ch == "#":
                infected.add((x - size // 2, y - size // 2))

    # Part 1
    x = y = 0
    direction = 0
    dirs = ((0, -1), (1, 0), (0, 1), (-1, 0))
    grid = set(infected)
    infections = 0
    for _ in range(bursts1):
        if (x, y) in grid:
            direction = (direction + 1) % 4
            grid.discard((x, y))
        else:
            direction = (direction - 1) % 4
            grid.add((x, y))
            infections += 1
        dx, dy = dirs[direction]
        x += dx
        y += dy
    part1 = infections

    # Part 2: four states per node.
    nodes = {pos: "infected" for pos in infected}
    x = y = 0
    direction = 0
    infections = 0
    for _ in range(bursts2):
        state = nodes.get((x, y), "clean")
        if state == "clean":
            direction = (direction - 1) % 4
            nodes[(x, y)] = "weakened"
        elif state == "weakened":
            nodes[(x, y)] = "infected"
            infections += 1
        elif state == "infected":
            direction = (direction + 1) % 4
            nodes[(x, y)] = "flagged"
        else:
            direction = (direction + 2) % 4
            del nodes[(x, y)]
        dx, dy = dirs[direction]
        x += dx
        y += dy
    return part1, infections


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
