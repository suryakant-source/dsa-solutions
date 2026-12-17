"""Advent of Code 2018 Day 15: Beverage Bandits."""

from collections import deque

NEIGHBOURS = ((0, -1), (-1, 0), (1, 0), (0, 1))  # reading order


def parse(text):
    grid = [list(line) for line in text.splitlines() if line.strip()]
    units = []
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch in "EG":
                units.append({"t": ch, "x": x, "y": y, "hp": 200})
                grid[y][x] = "."
    return grid, units


def distances(grid, start, blocked):
    dist = {start: 0}
    queue = deque([start])
    height = len(grid)
    while queue:
        x, y = queue.popleft()
        for dx, dy in NEIGHBOURS:
            nx, ny = x + dx, y + dy
            if not (0 <= ny < height and 0 <= nx < len(grid[ny])):
                continue
            if (nx, ny) in dist or (nx, ny) in blocked or grid[ny][nx] != ".":
                continue
            dist[(nx, ny)] = dist[(x, y)] + 1
            queue.append((nx, ny))
    return dist


def play(grid, units, elf_power=3):
    units = [dict(u) for u in units]
    rounds = 0
    while True:
        units.sort(key=lambda u: (u["y"], u["x"]))
        for unit in units:
            if unit["hp"] <= 0:
                continue
            enemies = [u for u in units if u["hp"] > 0 and u["t"] != unit["t"]]
            if not enemies:
                return (rounds, sum(u["hp"] for u in units if u["hp"] > 0),
                        sum(1 for u in units if u["t"] == "E" and u["hp"] > 0))

            def weakest_adjacent():
                best = None
                for enemy in enemies:
                    if abs(enemy["x"] - unit["x"]) + abs(enemy["y"] - unit["y"]) == 1:
                        key = (enemy["hp"], enemy["y"], enemy["x"])
                        if best is None or key < best[0]:
                            best = (key, enemy)
                return best[1] if best else None

            target = weakest_adjacent()
            if target is None:
                blocked = {(u["x"], u["y"]) for u in units if u["hp"] > 0 and u is not unit}
                in_range = set()
                for enemy in enemies:
                    for dx, dy in NEIGHBOURS:
                        nx, ny = enemy["x"] + dx, enemy["y"] + dy
                        if grid[ny][nx] == "." and (nx, ny) not in blocked:
                            in_range.add((nx, ny))
                if in_range:
                    dist = distances(grid, (unit["x"], unit["y"]), blocked)
                    options = [(dist[s], s[1], s[0], s) for s in in_range if s in dist]
                    if options:
                        goal = min(options)[3]
                        from_goal = distances(grid, goal, blocked)
                        steps = []
                        for dx, dy in NEIGHBOURS:
                            nx, ny = unit["x"] + dx, unit["y"] + dy
                            if (nx, ny) in from_goal and (nx, ny) not in blocked and grid[ny][nx] == ".":
                                steps.append((from_goal[(nx, ny)], ny, nx))
                        if steps:
                            _, ny, nx = min(steps)
                            unit["x"], unit["y"] = nx, ny
                target = weakest_adjacent()
            if target is not None:
                target["hp"] -= elf_power if unit["t"] == "E" else 3
        rounds += 1
        if (not any(u["t"] == "E" and u["hp"] > 0 for u in units)
                or not any(u["t"] == "G" and u["hp"] > 0 for u in units)):
            return (rounds, sum(u["hp"] for u in units if u["hp"] > 0),
                    sum(1 for u in units if u["t"] == "E" and u["hp"] > 0))


def solve(text):
    grid, units = parse(text)
    rounds, hp, _ = play(grid, units)
    part1 = rounds * hp
    elves = sum(1 for u in units if u["t"] == "E")
    power = 4
    while True:
        g, u = parse(text)
        rounds, hp, survivors = play(g, u, power)
        if survivors == elves:
            return part1, rounds * hp
        power += 1


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
