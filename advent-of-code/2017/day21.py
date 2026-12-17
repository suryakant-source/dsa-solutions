"""Advent of Code 2017 Day 21: Fractal Art."""


def variants(pattern):
    rows = pattern.split("/")
    seen = set()
    grid = rows
    for _ in range(4):
        seen.add("/".join(grid))
        seen.add("/".join(row[::-1] for row in grid))
        grid = ["".join(grid[len(grid) - 1 - c][r] for c in range(len(grid)))
                for r in range(len(grid))]
    return seen


def parse(text):
    rules = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        left, right = line.split(" => ")
        for variant in variants(left):
            rules[variant] = right
    return rules


def split_grid(grid):
    size = len(grid)
    if size % 2 == 0:
        step = 2
    else:
        step = 3
    blocks = []
    for by in range(0, size, step):
        row_blocks = []
        for bx in range(0, size, step):
            rows = [grid[by + r][bx:bx + step] for r in range(step)]
            row_blocks.append("/".join(rows))
        blocks.append(row_blocks)
    return blocks, step


def join_blocks(blocks):
    out = []
    for row_blocks in blocks:
        pieces = [b.split("/") for b in row_blocks]
        for r in range(len(pieces[0])):
            out.append("".join(piece[r] for piece in pieces))
    return out


def solve(text, iterations=(5, 18)):
    rules = parse(text)
    grid = [".#.", "..#", "###"]
    counts = []
    for step in range(1, max(iterations) + 1):
        blocks, _ = split_grid(grid)
        new_blocks = [[rules[block] for block in row] for row in blocks]
        grid = join_blocks(new_blocks)
        counts.append(sum(row.count("#") for row in grid))
    return counts[iterations[0] - 1], counts[iterations[1] - 1]


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
