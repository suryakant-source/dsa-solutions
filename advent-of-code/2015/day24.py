"""Advent of Code 2015 Day 24: It Hangs in the Balance."""

from itertools import combinations


def can_split(items, target, groups):
    if groups == 1:
        return sum(items) == target
    items = sorted(items, reverse=True)

    def rec(idx, bins):
        if idx == len(items):
            return all(b == target for b in bins)
        value = items[idx]
        seen = set()
        for i in range(len(bins)):
            if bins[i] in seen:
                continue
            seen.add(bins[i])
            if bins[i] + value <= target:
                bins[i] += value
                if rec(idx + 1, bins):
                    return True
                bins[i] -= value
        return False

    return rec(0, [0] * groups)


def ideal_qe(weights, groups):
    total = sum(weights)
    if total % groups:
        return None
    target = total // groups
    n = len(weights)
    for k in range(1, n + 1):
        candidates = []
        for combo in combinations(range(n), k):
            if sum(weights[i] for i in combo) == target:
                qe = 1
                for i in combo:
                    qe *= weights[i]
                candidates.append((qe, combo))
        if not candidates:
            continue
        candidates.sort()
        for qe, combo in candidates:
            chosen = set(combo)
            rest = [weights[i] for i in range(n) if i not in chosen]
            if can_split(rest, target, groups - 1):
                return qe
    return None


def solve(text):
    weights = [int(x) for x in text.split()]
    return ideal_qe(weights, 3), ideal_qe(weights, 4)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
