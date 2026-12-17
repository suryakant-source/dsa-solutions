"""Advent of Code 2018 Day 7: The Sum of Its Parts."""

import heapq
import re


def parse(text):
    needs = {}
    for line in text.splitlines():
        m = re.search(r"Step (\w) must be finished before step (\w) can begin", line)
        if not m:
            continue
        first, second = m.group(1), m.group(2)
        needs.setdefault(second, set()).add(first)
        needs.setdefault(first, set())
    return needs


def solve(text, workers=5, base=60):
    needs = parse(text)
    # Part 1
    remaining = {k: set(v) for k, v in needs.items()}
    ready = [k for k, v in remaining.items() if not v]
    heapq.heapify(ready)
    order = []
    while ready:
        step = heapq.heappop(ready)
        order.append(step)
        del remaining[step]
        for other, req in remaining.items():
            if step in req:
                req.discard(step)
                if not req:
                    heapq.heappush(ready, other)
    part1 = "".join(order)

    # Part 2
    remaining = {k: set(v) for k, v in needs.items()}
    done = set()
    ready = [k for k, v in remaining.items() if not v]
    heapq.heapify(ready)
    in_progress = []
    time = 0
    while len(done) < len(needs):
        while ready and len(in_progress) < workers:
            step = heapq.heappop(ready)
            heapq.heappush(in_progress, (time + base + ord(step) - 64, step))
        if not in_progress:
            break
        time, step = heapq.heappop(in_progress)
        done.add(step)
        for other, req in remaining.items():
            if step in req:
                req.discard(step)
                if not req and other not in done:
                    heapq.heappush(ready, other)
    return part1, time


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
