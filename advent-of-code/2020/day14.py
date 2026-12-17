#!/usr/bin/env python3
"""AoC 2020 Day 14: Docking Data."""
import itertools
import re
import sys


def main():
    lines = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    mem = {}
    mask = ""
    for line in lines:
        if line.startswith("mask"):
            mask = line.split("= ")[1]
        else:
            addr, val = (int(v) for v in re.findall(r"\d+", line))
            v = val
            for i, ch in enumerate(mask):
                bit = 35 - i
                if ch == "1":
                    v |= 1 << bit
                elif ch == "0":
                    v &= ~(1 << bit)
            mem[addr] = v
    print("Part 1:", sum(mem.values()))

    widest = max(l.count("X") for l in lines if l.startswith("mask"))
    if widest > 12:
        print("Part 2: skipped (a mask has %d floating bits)" % widest)
        return
    mem = {}
    mask = ""
    for line in lines:
        if line.startswith("mask"):
            mask = line.split("= ")[1]
        else:
            addr, val = (int(v) for v in re.findall(r"\d+", line))
            base = addr
            for i, ch in enumerate(mask):
                bit = 35 - i
                if ch == "1":
                    base |= 1 << bit
            floating = [35 - i for i, ch in enumerate(mask) if ch == "X"]
            for combo in itertools.product((0, 1), repeat=len(floating)):
                a = base
                for bit, v in zip(floating, combo):
                    if v:
                        a |= 1 << bit
                    else:
                        a &= ~(1 << bit)
                mem[a] = val
    print("Part 2:", sum(mem.values()))


if __name__ == "__main__":
    main()
