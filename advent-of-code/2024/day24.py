"""Advent of Code 2024, day 24."""

import random
import sys
from pathlib import Path

OPS = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "XOR": lambda a, b: a ^ b}


def parse(text):
    head, tail = text.strip().split("\n\n")
    values = {}
    for line in head.strip().split("\n"):
        name, value = line.split(": ")
        values[name] = int(value)
    gates = []
    for line in tail.strip().split("\n"):
        if not line.strip():
            continue
        left, target = line.split(" -> ")
        a, op, b = left.split()
        gates.append((a, op, b, target))
    return values, gates


def evaluate(values, gates):
    values = dict(values)
    pending = list(gates)
    while pending:
        progress = False
        rest = []
        for a, op, b, out in pending:
            if a in values and b in values:
                values[out] = OPS[op](values[a], values[b])
                progress = True
            else:
                rest.append((a, op, b, out))
        pending = rest
        if not progress:
            break
    return values


def part_one(values, gates):
    values = evaluate(values, gates)
    bits = sorted(name for name in values if name.startswith("z"))
    result = 0
    for i, name in enumerate(bits):
        if values[name]:
            result |= 1 << i
    return result


def swap_names(gates, n1, n2):
    """Exchange the output wires of the two gates that drive n1 and n2."""

    def r(x):
        return n2 if x == n1 else (n1 if x == n2 else x)

    return [(a, op, b, r(out)) for a, op, b, out in gates]


def first_broken_bit(gates, nbits):
    idx = {}
    for a, op, b, out in gates:
        idx[(op, frozenset((a, b)))] = out

    def go(op, a, b):
        return idx.get((op, frozenset((a, b))))

    def readers(op, wire):
        out = []
        for a, o, b, t in gates:
            if o == op and (a == wire or b == wire):
                out.append((b if a == wire else a, t))
        return out

    carry = None
    for i in range(nbits):
        X, Y = f"x{i:02d}", f"y{i:02d}"
        s = go("XOR", X, Y)
        a1 = go("AND", X, Y)
        if s is None or a1 is None:
            return i
        z = f"z{i:02d}"
        if i == 0:
            if s != z:
                return i
            carry = a1
            continue
        xs = readers("XOR", s)
        if not xs:
            return i
        other, out = xs[0]
        if other != carry or out != z:
            return i
        ags = readers("AND", s)
        if not ags:
            return i
        other, a2 = ags[0]
        if other != carry:
            return i
        ogs = readers("OR", a1)
        if not ogs:
            return i
        other, cout = ogs[0]
        if other != a2:
            return i
        carry = cout
    if carry != f"z{nbits:02d}":
        return nbits
    return None


def candidate_wires(gates, nbits, idx):
    i = min(idx, nbits - 1)
    X, Y = f"x{i:02d}", f"y{i:02d}"
    wires = {X, Y, f"z{i:02d}", f"z{nbits:02d}"}
    idx_map = {}
    for a, op, b, out in gates:
        idx_map[(op, frozenset((a, b)))] = out
    s = idx_map.get(("XOR", frozenset((X, Y))))
    a1 = idx_map.get(("AND", frozenset((X, Y))))
    if s:
        wires.add(s)
    if a1:
        wires.add(a1)
    for _ in range(2):
        add = set()
        for a, op, b, out in gates:
            if a in wires or b in wires:
                add.add(out)
            if out in wires:
                add.add(a)
                add.add(b)
        wires |= add
    return sorted(wires)


def adds_correctly(gates, nbits, trials=40):
    xs = [f"x{i:02d}" for i in range(nbits)]
    ys = [f"y{i:02d}" for i in range(nbits)]
    zs = [f"z{i:02d}" for i in range(nbits + 1)]
    full = (1 << nbits) - 1
    tests = [(0, 0), (full, full), (1, 0), (0, 1), (full, 1), (1, full)]
    rnd = random.Random(20241224)
    for _ in range(trials):
        tests.append((rnd.getrandbits(nbits), rnd.getrandbits(nbits)))
    for xv, yv in tests:
        vals = {}
        for i, n in enumerate(xs):
            vals[n] = (xv >> i) & 1
        for i, n in enumerate(ys):
            vals[n] = (yv >> i) & 1
        got = evaluate(vals, gates)
        total = 0
        for i, n in enumerate(zs):
            if got.get(n):
                total |= 1 << i
        if total != xv + yv:
            return False, (xv, yv, total, xv + yv)
    return True, None


def part_two(gates, nbits):
    work = list(gates)
    swaps = []
    for _ in range(4):
        broken = first_broken_bit(work, nbits)
        if broken is None:
            break
        best = None
        cands = candidate_wires(work, nbits, broken)
        for j, n1 in enumerate(cands):
            for n2 in cands[j + 1:]:
                trial = swap_names(work, n1, n2)
                score = first_broken_bit(trial, nbits)
                rank = nbits + 1 if score is None else score
                if best is None or rank > best[0]:
                    best = (rank, n1, n2)
        if best is None or best[0] <= broken:
            print("stuck at bit", broken, "candidates", cands, "best", best)
            return None
        swaps.append((best[1], best[2]))
        work = swap_names(work, best[1], best[2])
    ok, detail = adds_correctly(work, nbits)
    if not ok:
        print("circuit still wrong:", detail, "swaps:", swaps)
        return None
    if first_broken_bit(work, nbits) is not None:
        print("structure still broken, swaps:", swaps)
        return None
    if len(swaps) != 4:
        print("warning: found", len(swaps), "swaps:", swaps)
    return ",".join(sorted(n for pair in swaps for n in pair))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    values, gates = parse(text)
    print("part 1:", part_one(values, gates))
    nbits = sum(1 for name in {g[3] for g in gates} if name.startswith("z")) - 1
    print("part 2:", part_two(gates, nbits))


if __name__ == "__main__":
    main()
