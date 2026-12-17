"""Advent of Code 2025, day 11."""

import sys
from functools import lru_cache
from pathlib import Path


def parse(text):
    graph = {}
    for line in text.strip().split("\n"):
        if not line.strip():
            continue
        name, rest = line.split(":")
        graph[name.strip()] = rest.split()
    return graph


def count_paths(graph, start, goal):
    @lru_cache(maxsize=None)
    def walk(node):
        if node == goal:
            return 1
        return sum(walk(nxt) for nxt in graph.get(node, []))

    return walk(start)


def part_one(graph):
    return count_paths(graph, "you", "out")


def part_two(graph):
    @lru_cache(maxsize=None)
    def walk(node, seen):
        if node == "out":
            return 1 if seen == 3 else 0
        total = 0
        for nxt in graph.get(node, []):
            mask = seen | (1 if nxt == "dac" else 0) | (2 if nxt == "fft" else 0)
            total += walk(nxt, mask)
        return total

    start = 0 | (1 if "svr" == "dac" else 0) | (2 if "svr" == "fft" else 0)
    return walk("svr", start)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    graph = parse(text)
    print("part 1:", part_one(graph))
    print("part 2:", part_two(graph))


if __name__ == "__main__":
    main()
