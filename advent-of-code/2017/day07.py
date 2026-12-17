"""Advent of Code 2017 Day 7: Recursive Circus."""

import re


def parse(text):
    weights = {}
    children = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.match(r"(\w+) \((\d+)\)(?: -> (.*))?", line)
        name = m.group(1)
        weights[name] = int(m.group(2))
        children[name] = [c.strip() for c in m.group(3).split(",")] if m.group(3) else []
    return weights, children


def tower_weight(name, weights, children, memo):
    if name in memo:
        return memo[name]
    total = weights[name] + sum(tower_weight(c, weights, children, memo) for c in children[name])
    memo[name] = total
    return total


def solve(text):
    weights, children = parse(text)
    has_parent = set()
    for kids in children.values():
        has_parent.update(kids)
    bottom = next(name for name in weights if name not in has_parent)

    memo = {}
    part2 = None
    stack = [bottom]
    while stack and part2 is None:
        node = stack.pop()
        kids = children[node]
        if not kids:
            continue
        totals = [tower_weight(c, weights, children, memo) for c in kids]
        if len(set(totals)) > 1:
            counts = {}
            for t in totals:
                counts[t] = counts.get(t, 0) + 1
            odd_total = min(counts, key=lambda t: counts[t])
            normal_total = max(counts, key=lambda t: counts[t])
            odd_child = kids[totals.index(odd_total)]
            if any(len(children[c]) == 0 or len(set(
                    tower_weight(g, weights, children, memo) for g in children[c])) == 1
                   for c in [odd_child]):
                part2 = weights[odd_child] + (normal_total - odd_total)
            else:
                stack.append(odd_child)
        else:
            stack.extend(kids)
    return bottom, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
