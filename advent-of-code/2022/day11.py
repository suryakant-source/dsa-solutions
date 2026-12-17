#!/usr/bin/env python3
"""AoC 2022 Day 11: Monkey in the Middle."""
import re
import sys
from math import gcd


def parse(text):
    monkeys = []
    for block in text.split("\n\n"):
        if not block.strip():
            continue
        items = [int(x) for x in re.search(r"Starting items: (.*)", block).group(1).split(",")]
        op = re.search(r"Operation: new = (.*)", block).group(1).strip()
        div = int(re.search(r"Test: divisible by (\d+)", block).group(1))
        t = int(re.search(r"If true: throw to monkey (\d+)", block).group(1))
        f = int(re.search(r"If false: throw to monkey (\d+)", block).group(1))
        monkeys.append({"items": items, "op": op, "div": div, "t": t, "f": f, "n": 0})
    return monkeys


def run(monkeys, rounds, relief):
    mod = 1
    for m in monkeys:
        mod = mod * m["div"] // gcd(mod, m["div"])
    for _ in range(rounds):
        for m in monkeys:
            while m["items"]:
                old = m["items"].pop(0)
                new = eval(m["op"], {"old": old})
                if relief:
                    new //= 3
                new %= mod
                m["n"] += 1
                monkeys[m["t"] if new % m["div"] == 0 else m["f"]]["items"].append(new)
    counts = sorted((m["n"] for m in monkeys), reverse=True)
    return counts[0] * counts[1]


def main():
    text = open("input.txt").read()
    print("Part 1:", run(parse(text), 20, True))
    print("Part 2:", run(parse(text), 10000, False))


if __name__ == "__main__":
    main()
