#!/usr/bin/env python3
"""AoC 2022 Day 16: Proboscidea Volcanium."""
import re
import sys
from collections import deque


def solve(valves, flows, start_time):
    names = [v for v in valves if flows[v] > 0]
    idx = {v: i for i, v in enumerate(names)}
    n = len(names)
    # all-pairs shortest distances over the valve graph
    dist = {}
    for s in valves:
        d = {s: 0}
        q = deque([s])
        while q:
            cur = q.popleft()
            for nb in valves[cur]:
                if nb not in d:
                    d[nb] = d[cur] + 1
                    q.append(nb)
        dist[s] = d
    full = (1 << n) - 1
    flowsum = [0] * (1 << n)
    for m in range(1, 1 << n):
        low = m & -m
        i = low.bit_length() - 1
        flowsum[m] = flowsum[m ^ low] + flows[names[i]]

    best_state = {}
    best_mask = {}
    start = ("AA", 0, start_time)
    stack = [(start, 0)]
    best_state[start] = 0
    while stack:
        (pos, mask, t), rel = stack.pop()
        if rel < best_state.get((pos, mask, t), -1):
            continue
        total = rel
        if total > best_mask.get(mask, -1):
            best_mask[mask] = total
        for v in names:
            i = idx[v]
            if mask >> i & 1:
                continue
            d = dist[pos][v]
            nt = t - d - 1
            if nt < 0:
                continue
            nm = mask | (1 << i)
            nrel = rel + flows[v] * nt
            key = (v, nm, nt)
            if nrel > best_state.get(key, -1):
                best_state[key] = nrel
                stack.append((key, nrel))
    one = max(best_mask.values()) if best_mask else 0
    # best_mask[m] so far is the best pressure from opening exactly m. Widen it
    # to "opening some subset of m": the two agents split the valves between
    # them and do not have to open all of them, so the split has to be allowed
    # to leave valves out. Without this the second agent is charged for valves
    # it cannot reach in time and the answer comes out too low.
    best = [best_mask.get(m, 0) for m in range(full + 1)]
    for i in range(n):
        bit = 1 << i
        for m in range(full + 1):
            if m & bit and best[m ^ bit] > best[m]:
                best[m] = best[m ^ bit]
    two = 0
    for m in range(full + 1):
        two = max(two, best[m] + best[full ^ m])
    return one, two


def main():
    valves = {}
    flows = {}
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        name = line.split()[1]
        rate = int(re.search(r"rate=(\d+)", line).group(1))
        targets = line.split("valve")[1].split(";")[0]
        targets = targets.replace("s", "", 1).replace(" ", "").split(",")
        valves[name] = [t for t in targets if t]
        flows[name] = rate
    p1, _ = solve(valves, flows, 30)
    _, p2 = solve(valves, flows, 26)
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
