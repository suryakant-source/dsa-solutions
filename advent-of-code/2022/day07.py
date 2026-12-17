#!/usr/bin/env python3
"""AoC 2022 Day 7: No Space Left On Device."""
import sys
from collections import defaultdict


def main():
    lines = open("input.txt").read().splitlines()
    children = defaultdict(set)
    filesize = defaultdict(int)
    stack = []  # tuple path of dir names below root
    children[()] = set()
    for line in lines:
        line = line.rstrip()
        if not line:
            continue
        path = tuple(stack)
        if line.startswith("$"):
            cmd = line[2:].split()
            if cmd[0] == "cd":
                if cmd[1] == "/":
                    stack = []
                elif cmd[1] == "..":
                    stack.pop()
                else:
                    stack.append(cmd[1])
                    children[path].add(tuple(stack))
                    children[tuple(stack)]
        elif line.startswith("dir "):
            children[path].add(path + (line.split()[1],))
            children[path + (line.split()[1],)]
        else:
            size, _name = line.split()
            filesize[path] += int(size)

    total = {}

    def calc(path):
        if path in total:
            return total[path]
        s = filesize[path] + sum(calc(c) for c in children[path])
        total[path] = s
        return s

    calc(())
    p1 = sum(v for v in total.values() if v <= 100000)
    need = 30000000 - (70000000 - total[()])
    p2 = min(v for v in total.values() if v >= need)
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
