"""Advent of Code 2016 Day 1: No Time for a Taxicab."""


def solve(text):
    moves = [m.strip() for m in text.replace("\n", " ").split(",") if m.strip()]
    x = y = 0
    facing = 0  # 0 north, 1 east, 2 south, 3 west
    steps = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    seen = {(0, 0)}
    first_twice = None
    for move in moves:
        turn = move[0]
        distance = int(move[1:])
        facing = (facing + (1 if turn == "R" else -1)) % 4
        dx, dy = steps[facing]
        for _ in range(distance):
            x += dx
            y += dy
            if first_twice is None and (x, y) in seen:
                first_twice = abs(x) + abs(y)
            seen.add((x, y))
    return abs(x) + abs(y), first_twice


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
