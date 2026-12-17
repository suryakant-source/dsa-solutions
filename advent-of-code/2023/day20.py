"""Advent of Code 2023, day 20."""

import sys
from collections import deque
from pathlib import Path


def parse(text):
    kinds = {}
    dests = {}
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        left, right = line.split(" -> ")
        targets = [t.strip() for t in right.split(",")]
        if left == "broadcaster":
            kinds["broadcaster"] = "b"
            dests["broadcaster"] = targets
        else:
            kind, name = left[0], left[1:]
            kinds[name] = kind
            dests[name] = targets
    inputs = {}
    for name, targets in dests.items():
        for target in targets:
            inputs.setdefault(target, []).append(name)
    return kinds, dests, inputs


def press(kinds, dests, inputs, state, counts, watch=None):
    queue = deque([("broadcaster", 0, "button")])
    counts[0] += 1
    fired = set()
    while queue:
        name, pulse, source = queue.popleft()
        if watch and name in watch and pulse == 0:
            fired.add(name)
        kind = kinds.get(name)
        if kind is None:
            continue
        if kind == "b":
            outgoing = pulse
        elif kind == "%":
            if pulse == 1:
                continue
            state[name] = 1 - state.get(name, 0)
            outgoing = state[name]
        else:
            state[name][source] = pulse
            outgoing = 0 if all(v == 1 for v in state[name].values()) else 1
        for target in dests[name]:
            counts[outgoing] += 1
            queue.append((target, outgoing, name))
    return fired


def press_collect(kinds, dests, inputs, state, watch, feeder):
    queue = deque([("broadcaster", 0, "button")])
    hits = {}
    while queue:
        name, pulse, source = queue.popleft()
        kind = kinds.get(name)
        if kind is None:
            continue
        if kind == "b":
            outgoing = pulse
        elif kind == "%":
            if pulse == 1:
                continue
            state[name] = 1 - state.get(name, 0)
            outgoing = state[name]
        else:
            state[name][source] = pulse
            outgoing = 0 if all(v == 1 for v in state[name].values()) else 1
        for target in dests[name]:
            if outgoing == 1 and name in watch and target == feeder:
                hits.setdefault(name, None)
            queue.append((target, outgoing, name))
    return hits


def part_two(kinds, dests, inputs):
    from math import gcd

    feeder = None
    for name, targets in dests.items():
        if "rx" in targets:
            feeder = name
    watch = set(inputs.get(feeder, []))
    state = build(kinds, dests, inputs)
    seen = {}
    presses = 0
    while len(seen) < len(watch) and presses < 20000:
        presses += 1
        hits = press_collect(kinds, dests, inputs, state, watch, feeder)
        for name in hits:
            if name not in seen:
                seen[name] = presses
    total = 1
    for value in seen.values():
        total = total * value // gcd(total, value)
    return total


def build(kinds, dests, inputs):
    state = {}
    for name, kind in kinds.items():
        if kind == "%":
            state[name] = 0
        elif kind == "&":
            state[name] = {src: 0 for src in inputs.get(name, [])}
    return state


def part_one(kinds, dests, inputs, presses=1000):
    state = build(kinds, dests, inputs)
    counts = [0, 0]
    for _ in range(presses):
        press(kinds, dests, inputs, state, counts)
    return counts[0] * counts[1]


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    kinds, dests, inputs = parse(text)
    print("part 1:", part_one(kinds, dests, inputs))
    print("part 2:", part_two(kinds, dests, inputs))


if __name__ == "__main__":
    main()
