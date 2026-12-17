"""Advent of Code 2018 Day 20: A Regular Map."""

from collections import deque

DIRECTIONS = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}


def build(regex):
    doors = {}
    stack = []
    positions = {(0, 0)}
    for ch in regex:
        if ch == "(":
            stack.append(positions)
            positions = set(positions)
        elif ch == "|":
            positions = set(stack[-1])
        elif ch == ")":
            positions = set(positions) | set(stack.pop())
        elif ch in DIRECTIONS:
            dx, dy = DIRECTIONS[ch]
            new_positions = set()
            for x, y in positions:
                nx, ny = x + dx, y + dy
                doors.setdefault((x, y), set()).add((nx, ny))
                doors.setdefault((nx, ny), set()).add((x, y))
                new_positions.add((nx, ny))
            positions = new_positions
    return doors


def solve(text, threshold=1000):
    regex = text.strip()
    doors = build(regex)
    dist = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        room = queue.popleft()
        for nb in doors.get(room, ()):
            if nb not in dist:
                dist[nb] = dist[room] + 1
                queue.append(nb)
    part1 = max(dist.values())
    part2 = sum(1 for d in dist.values() if d >= threshold)
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
