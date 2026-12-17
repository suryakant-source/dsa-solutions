"""Advent of Code 2026, day 9."""

import sys
from pathlib import Path

UP, DOWN, LEFT, RIGHT = "U", "D", "L", "R"
SHAPES = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}
DELTA = {UP: (-1, 0), DOWN: (1, 0), LEFT: (0, -1), RIGHT: (0, 1)}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def deduce(grid):
    rows = len(grid)
    cols = len(grid[0])
    board = [list(row) for row in grid]

    def possible(r, c, shape_dirs):
        for d in (UP, DOWN, LEFT, RIGHT):
            dr, dc = DELTA[d]
            nr, nc = r + dr, c + dc
            inside = 0 <= nr < rows and 0 <= nc < cols
            if d in shape_dirs:
                if not inside:
                    return False
                if board[nr][nc] == "#":
                    return False
                if board[nr][nc] in SHAPES and OPPOSITE[d] not in SHAPES[board[nr][nc]]:
                    return False
            else:
                if inside and board[nr][nc] in SHAPES and OPPOSITE[d] in SHAPES[board[nr][nc]]:
                    return False
        return True

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if board[r][c] != ".":
                    continue
                options = [ch for ch, dirs in SHAPES.items() if possible(r, c, dirs)]
                if len(options) == 1:
                    board[r][c] = options[0]
                    changed = True
    return ["".join(row) for row in board]


def part_one(grid):
    board = deduce(grid)
    total = 0
    for r, row in enumerate(board):
        for c, ch in enumerate(row):
            if ch in COST:
                total += COST[ch] * (1 + r + 1000 * c)
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = [line.strip() for line in text.strip().split("\n") if line.strip()]
    print("part 1:", part_one(grid))


if __name__ == "__main__":
    main()
