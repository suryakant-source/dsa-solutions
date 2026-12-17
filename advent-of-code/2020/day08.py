#!/usr/bin/env python3
"""AoC 2020 Day 8: Handheld Halting."""
import sys


def run(prog):
    acc = 0
    i = 0
    seen = set()
    while i < len(prog):
        if i in seen:
            return acc, False
        seen.add(i)
        op, arg = prog[i]
        if op == "acc":
            acc += arg
            i += 1
        elif op == "jmp":
            i += arg
        else:
            i += 1
    return acc, True


def main():
    prog = []
    for line in open("input.txt").read().splitlines():
        if line.strip():
            op, arg = line.split()
            prog.append((op, int(arg)))
    print("Part 1:", run(prog)[0])
    for i, (op, arg) in enumerate(prog):
        if op in ("jmp", "nop"):
            test = list(prog)
            test[i] = ("nop" if op == "jmp" else "jmp", arg)
            acc, ok = run(test)
            if ok:
                print("Part 2:", acc)
                break


if __name__ == "__main__":
    main()
