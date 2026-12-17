"""Advent of Code 2018 Day 13: Mine Cart Madness."""

DIRECTIONS = {"<": (-1, 0), ">": (1, 0), "^": (0, -1), "v": (0, 1)}


def solve(text):
    grid = [list(line) for line in text.splitlines()]
    carts = []
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch in DIRECTIONS:
                dx, dy = DIRECTIONS[ch]
                carts.append([x, y, dx, dy, 0])
                grid[y][x] = "|" if ch in "^v" else "-"

    def run(remove_crashes):
        state = [cart[:] for cart in carts]
        while True:
            state.sort(key=lambda c: (c[1], c[0]))
            occupied = {(c[0], c[1]): c for c in state}
            crashed = set()
            for cart in state:
                if id(cart) in crashed:
                    continue
                x, y, dx, dy, turns = cart
                del occupied[(x, y)]
                nx, ny = x + dx, y + dy
                if not (0 <= ny < len(grid) and 0 <= nx < len(grid[ny])):
                    raise ValueError("cart left the map at %d,%d" % (nx, ny))
                track = grid[ny][nx]
                if track == "+":
                    if turns == 0:
                        dx, dy = dy, -dx
                    elif turns == 2:
                        dx, dy = -dy, dx
                    turns = (turns + 1) % 3
                elif track == "/":
                    dx, dy = -dy, -dx
                elif track == "\\":
                    dx, dy = dy, dx
                cart[0], cart[1], cart[2], cart[3], cart[4] = nx, ny, dx, dy, turns
                if (nx, ny) in occupied:
                    other = occupied.pop((nx, ny))
                    if not remove_crashes:
                        return "%d,%d" % (nx, ny)
                    crashed.add(id(cart))
                    crashed.add(id(other))
                else:
                    occupied[(nx, ny)] = cart
            if remove_crashes:
                state = [c for c in state if id(c) not in crashed]
                if len(state) == 1:
                    return "%d,%d" % (state[0][0], state[0][1])
                if not state:
                    return None

    return run(False), run(True)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
