"""Advent of Code 2015 Day 6: Probably a Fire Hazard."""


def parse(line):
    if line.startswith("turn on "):
        op, rest = "on", line[len("turn on "):]
    elif line.startswith("turn off "):
        op, rest = "off", line[len("turn off "):]
    else:
        op, rest = "toggle", line[len("toggle "):]
    a, b = rest.split(" through ")
    x1, y1 = (int(v) for v in a.split(","))
    x2, y2 = (int(v) for v in b.split(","))
    return op, x1, y1, x2, y2


def solve(text, size=1000):
    ops = [parse(line.strip()) for line in text.splitlines() if line.strip()]

    # Part 1: each row is one integer used as a bitmask of lit lights.
    rows = [0] * size
    for op, x1, y1, x2, y2 in ops:
        mask = ((1 << (x2 - x1 + 1)) - 1) << x1
        if op == "on":
            for y in range(y1, y2 + 1):
                rows[y] |= mask
        elif op == "off":
            inv = ~mask
            for y in range(y1, y2 + 1):
                rows[y] &= inv
        else:
            for y in range(y1, y2 + 1):
                rows[y] ^= mask
    part1 = sum(bin(r).count("1") for r in rows)

    # Part 2: brightness. Byte rows are updated with C-speed translate tables;
    # if a cell would overflow a byte we fall back to plain per-cell arithmetic.
    inc1 = bytes(min(255, i + 1) for i in range(256))
    dec1 = bytes(max(0, i - 1) for i in range(256))
    inc2 = bytes(min(255, i + 2) for i in range(256))
    table = {"on": inc1, "off": dec1, "toggle": inc2}

    grid = [bytearray(size) for _ in range(size)]
    slow = False
    for op, x1, y1, x2, y2 in ops:
        t = table[op]
        for y in range(y1, y2 + 1):
            if not slow:
                seg = grid[y][x1:x2 + 1]
                if max(seg, default=0) > 250:
                    grid = [list(r) for r in grid]
                    slow = True
                else:
                    grid[y][x1:x2 + 1] = seg.translate(t)
                    continue
            row = grid[y]
            if op == "on":
                for x in range(x1, x2 + 1):
                    row[x] += 1
            elif op == "off":
                for x in range(x1, x2 + 1):
                    if row[x]:
                        row[x] -= 1
            else:
                for x in range(x1, x2 + 1):
                    row[x] += 2
    part2 = sum(sum(r) for r in grid)
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
