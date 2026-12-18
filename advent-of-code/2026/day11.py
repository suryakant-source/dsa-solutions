"""Advent of Code 2026 Day 11: Sprawling Warehouse.

Every instruction is an affine map on the accumulator - acc = acc + X is
x -> x + X, and acc = X - acc is x -> X - x - so the whole program is a
piecewise affine function of the starting value, with slope 1 or -1 on each
piece.  A condition only ever cuts a piece in two, at the point where the
accumulator crosses Y.

Part 1 evaluates the function at 2026.  Part 2 solves slope*x + offset = 2026
on every piece, which counts the location IDs that land on 2026 exactly.
"""

import re

INF = float("inf")


def parse(lines):
    prog = []
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        cond = None
        m = re.search(r"\s+if\s+acc\s*([<>])\s*(-?\d+)$", line)
        if m:
            cond = (m.group(1), int(m.group(2)))
            line = line[:m.start()].strip()
        m = re.match(r"^acc\s*=\s*acc\s*\+\s*(-?\d+)$", line)
        if m:
            prog.append((1, int(m.group(1)), cond))
            continue
        m = re.match(r"^acc\s*=\s*(-?\d+)\s*-\s*acc$", line)
        if m:
            prog.append((-1, int(m.group(1)), cond))
            continue
        raise ValueError("cannot parse instruction: %r" % raw)
    return prog


def split(piece, cond):
    """Cut a piece into (where the condition holds, where it does not)."""
    lo, hi, s, o = piece
    if cond is None:
        return [(lo, hi)], []
    op, y = cond
    if s == 1:
        cut = (y - 1 - o) if op == "<" else (y + 1 - o)
        yes = (lo, min(hi, cut)) if op == "<" else (max(lo, cut), hi)
    else:
        cut = (o - y + 1) if op == "<" else (o - y - 1)
        yes = (max(lo, cut), hi) if op == "<" else (lo, min(hi, cut))
    ylo, yhi = yes
    if ylo > yhi:
        return [], [(lo, hi)]
    no = []
    if lo < ylo:
        no.append((lo, ylo - 1))
    if yhi < hi:
        no.append((yhi + 1, hi))
    return [(ylo, yhi)], no


def merge(pieces):
    out = []
    for p in sorted(pieces, key=lambda t: t[0]):
        if out and out[-1][1] + 1 >= p[0] and out[-1][2:] == p[2:]:
            out[-1] = (out[-1][0], max(out[-1][1], p[1]), out[-1][2], out[-1][3])
        else:
            out.append(p)
    return out


def build(prog, cap=400000):
    pieces = [(-INF, INF, 1, 0)]
    for (s2, o2, cond) in prog:
        nxt = []
        for p in pieces:
            lo, hi, s, o = p
            yes, no = split(p, cond)
            for (a, b) in yes:
                nxt.append((a, b, s2 * s, s2 * o + o2))
            for (a, b) in no:
                nxt.append((a, b, s, o))
        pieces = merge(nxt)
        if len(pieces) > cap:
            raise RuntimeError("piece count grew past %d" % cap)
    return pieces


def apply_at(pieces, x):
    for lo, hi, s, o in pieces:
        if lo <= x <= hi:
            return s * x + o
    raise ValueError("no piece covers %r" % (x,))


def count_target(pieces, target):
    total = 0
    for lo, hi, s, o in pieces:
        num = target - o
        x = num if s == 1 else -num
        if lo <= x <= hi:
            total += 1
    return total


def transform(ivals, s, o):
    out = []
    for lo, hi in ivals:
        if s == 1:
            out.append((lo - o, hi - o))
        else:
            out.append((o - hi, o - lo))
    return norm(out)


def clip(ivals, op, y, strict=True):
    """Keep the part of each interval where acc op y holds.

    strict=True is the condition itself (acc < y, acc > y); strict=False is its
    complement (acc >= y, acc <= y), which is what the untouched values keep.
    """
    out = []
    for lo, hi in ivals:
        if op == "<":
            if strict:
                a, b = lo, min(hi, y - 1)
            else:
                a, b = max(lo, y), hi
        else:
            if strict:
                a, b = max(lo, y + 1), hi
            else:
                a, b = lo, min(hi, y)
        if a <= b:
            out.append((a, b))
    return out


def norm(ivals):
    if not ivals:
        return []
    ivals = sorted(ivals)
    out = [list(ivals[0])]
    for lo, hi in ivals[1:]:
        if lo <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return [(a, b) for a, b in out]


def preimage(prog, target, cap=200000):
    cur = [(target, target)]
    for (s2, o2, cond) in reversed(prog):
        moved = transform(cur, s2, o2)
        if cond is None:
            cur = moved
        else:
            op, y = cond
            keep = clip(cur, op, y, strict=False)
            cur = norm(clip(moved, op, y) + keep)
        if len(cur) > cap:
            raise RuntimeError("preimage grew past %d intervals" % cap)
    return cur


def run_program(prog, start):
    acc = start
    for (s2, o2, cond) in prog:
        if cond is not None:
            op, y = cond
            if op == "<" and not (acc < y):
                continue
            if op == ">" and not (acc > y):
                continue
        acc = acc + o2 if s2 == 1 else o2 - acc
    return acc


def main():
    prog = parse(open("input.txt").read().splitlines())
    print("stage: %d instructions" % len(prog), flush=True)
    print("Part 1:", run_program(prog, 2026), flush=True)
    try:
        iv = preimage(prog, 2026)
    except RuntimeError as exc:
        print("stage: %s" % exc, flush=True)
        return
    total = sum(b - a + 1 for a, b in iv)
    print("stage: preimage is %d intervals" % len(iv), flush=True)
    print("Part 2:", total, flush=True)


if __name__ == "__main__":
    main()
