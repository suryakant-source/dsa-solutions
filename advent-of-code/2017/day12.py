"""Advent of Code 2017 Day 12: Digital Plumber."""


def parse(text):
    graph = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        left, right = line.split(" <-> ")
        graph[int(left)] = [int(v) for v in right.split(",")]
    return graph


def reachable(graph, start):
    seen = {start}
    stack = [start]
    while stack:
        node = stack.pop()
        for nb in graph[node]:
            if nb not in seen:
                seen.add(nb)
                stack.append(nb)
    return seen


def solve(text):
    graph = parse(text)
    part1 = len(reachable(graph, 0))
    seen = set()
    groups = 0
    for node in graph:
        if node not in seen:
            groups += 1
            seen |= reachable(graph, node)
    return part1, groups


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
