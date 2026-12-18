"""Advent of Code 2026 Day 7: Lava Flows.

Every line is one constraint on a 2D location:
    NAME is at X,Y
    NAME is +DX,+DY from OTHER
    NAME is between OTHER1 and OTHER2

A name may be constrained more than once - the file carries plenty of extra
instructions - so every line is kept.  Two midpoint lines on the same name are
what pins a third name down: if RHTC is between WFFG and QNCRK and also
between QNCRK and X, then X is WFFG.  Keeping only one line per name loses
exactly that inference, so nothing here is keyed by name.

Resolution is a direct substitution pass followed by an exact linear solve per
connected group of names.  Fractions throughout, so a midpoint never drifts.

Part 1 is the coordinates of SHOVEL.  Part 2 is the coordinates of the location
named X - the barrel is "under a giant X", and X is a name in the instruction
list, not a shape drawn on the map.
"""

import re
from fractions import Fraction

AT = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
OFF = re.compile(r"^([A-Z]+) is ([+-]?\d+),\s*([+-]?\d+) from ([A-Z]+)$")
MID = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")


def parse(lines):
    ats, offs, mids, bad = [], [], [], []
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        m = AT.match(line)
        if m:
            ats.append((m.group(1), Fraction(int(m.group(2))), Fraction(int(m.group(3)))))
            continue
        m = OFF.match(line)
        if m:
            offs.append((m.group(1), Fraction(int(m.group(2))),
                         Fraction(int(m.group(3))), m.group(4)))
            continue
        m = MID.match(line)
        if m:
            mids.append((m.group(1), m.group(2), m.group(3)))
            continue
        bad.append(line)
    return ats, offs, mids, bad


def solve(lines):
    ats, offs, mids, bad = parse(lines)
    names = set()
    for n, _, _ in ats:
        names.add(n)
    for n, _, _, o in offs:
        names.add(n)
        names.add(o)
    for n, a, b in mids:
        names.update((n, a, b))

    at = {}
    for n, x, y in ats:
        at.setdefault(n, (x, y))

    changed = True
    while changed:
        changed = False
        for n, dx, dy, o in offs:
            if n in at and o not in at:
                at[o] = (at[n][0] - dx, at[n][1] - dy)
                changed = True
            elif o in at and n not in at:
                at[n] = (at[o][0] + dx, at[o][1] + dy)
                changed = True
        for n, a, b in mids:
            if n in at and a in at and b not in at:
                at[b] = (2 * at[n][0] - at[a][0], 2 * at[n][1] - at[a][1])
                changed = True
            elif n in at and b in at and a not in at:
                at[a] = (2 * at[n][0] - at[b][0], 2 * at[n][1] - at[b][1])
                changed = True
            elif a in at and b in at and n not in at:
                at[n] = ((at[a][0] + at[b][0]) / 2, (at[a][1] + at[b][1]) / 2)
                changed = True

    parent = {n: n for n in names}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for n, _, _, o in offs:
        union(n, o)
    for n, a, b in mids:
        union(n, a)
        union(n, b)

    groups = {}
    for n in names:
        groups.setdefault(find(n), []).append(n)

    for root, members in groups.items():
        unknown = [n for n in members if n not in at]
        if not unknown:
            continue
        idx = {v: i for i, v in enumerate(unknown)}
        nv = len(unknown)
        rows = []
        for n, dx, dy, o in offs:
            if find(n) != root:
                continue
            row = [Fraction(0)] * (nv + 2)
            rx, ry = dx, dy
            for var, sign in ((n, 1), (o, -1)):
                if var in idx:
                    row[idx[var]] += sign
                else:
                    rx -= sign * at[var][0]
                    ry -= sign * at[var][1]
            row[nv] = rx
            row[nv + 1] = ry
            rows.append(row)
        for n, a, b in mids:
            if find(n) != root:
                continue
            row = [Fraction(0)] * (nv + 2)
            rx, ry = Fraction(0), Fraction(0)
            for var, coef in ((n, 2), (a, -1), (b, -1)):
                if var in idx:
                    row[idx[var]] += coef
                else:
                    rx -= coef * at[var][0]
                    ry -= coef * at[var][1]
            row[nv] = rx
            row[nv + 1] = ry
            rows.append(row)
        sol = gauss(rows, nv)
        if sol is None:
            continue
        for var, (sx, sy) in zip(unknown, sol):
            at[var] = (sx, sy)
    at = _dense_solve(names, ats, offs, mids, at)
    return at, bad


def gauss(M, n):
    row = 0
    piv = []
    for col in range(n):
        p = None
        for i in range(row, len(M)):
            if M[i][col] != 0:
                p = i
                break
        if p is None:
            continue
        M[row], M[p] = M[p], M[row]
        pv = M[row][col]
        M[row] = [v / pv for v in M[row]]
        for i in range(len(M)):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[row])]
        piv.append(col)
        row += 1
    if len(piv) < n:
        return None
    for i in range(row, len(M)):
        if M[i][n] != 0 or M[i][n + 1] != 0:
            return None
    sol = [(Fraction(0), Fraction(0))] * n
    for r, col in enumerate(piv):
        sol[col] = (M[r][n], M[r][n + 1])
    return sol


def _dense_solve(names, ats, offs, mids, at):
    """Fallback for a group the substitution pass cannot finish.

    Builds the whole linear system, uses numpy to say which names are actually
    pinned down (a name is pinned only if it is zero in every null-space
    direction), then verifies the resulting numbers exactly with fractions
    against every equation.  A number that does not verify is thrown away, so
    this can add answers but cannot invent one.
    """
    try:
        import numpy as np
    except ImportError:
        return at
    names = sorted(names)
    idx = {n: i for i, n in enumerate(names)}
    rows, bx, by = [], [], []
    for n, x, y in ats:
        row = [0.0] * len(names)
        row[idx[n]] = 1.0
        rows.append(row)
        bx.append(float(x))
        by.append(float(y))
    for n, dx, dy, o in offs:
        row = [0.0] * len(names)
        row[idx[n]] += 1.0
        row[idx[o]] -= 1.0
        rows.append(row)
        bx.append(float(dx))
        by.append(float(dy))
    for n, a, b in mids:
        row = [0.0] * len(names)
        row[idx[n]] += 2.0
        row[idx[a]] -= 1.0
        row[idx[b]] -= 1.0
        rows.append(row)
        bx.append(0.0)
        by.append(0.0)
    if not rows:
        return at
    A = np.array(rows)
    u, sv, vt = np.linalg.svd(A, full_matrices=True)
    tol = max(A.shape) * (sv[0] if len(sv) else 0.0) * 1e-12
    nullrows = [i for i in range(len(vt)) if i >= len(sv) or sv[i] <= tol]
    fixed = [i for i in range(len(names))
             if all(abs(vt[r][i]) < 1e-9 for r in nullrows)]
    if not fixed:
        return at
    solx = np.linalg.lstsq(A, np.array(bx), rcond=None)[0]
    soly = np.linalg.lstsq(A, np.array(by), rcond=None)[0]
    cand = {}
    for i in fixed:
        cand[names[i]] = (Fraction(int(round(solx[i] * 2)), 2),
                          Fraction(int(round(soly[i] * 2)), 2))
    trial = dict(at)
    trial.update(cand)
    ok = True
    for n, x, y in ats:
        if n in trial and trial[n] != (x, y):
            ok = False
            break
    if ok:
        for n, dx, dy, o in offs:
            if n in trial and o in trial:
                if trial[n][0] - trial[o][0] != dx or trial[n][1] - trial[o][1] != dy:
                    ok = False
                    break
    if ok:
        for n, a, b in mids:
            if n in trial and a in trial and b in trial:
                if (trial[a][0] + trial[b][0] != 2 * trial[n][0]
                        or trial[a][1] + trial[b][1] != 2 * trial[n][1]):
                    ok = False
                    break
    if ok:
        at.update(cand)
    return at


def fmt(p):
    x, y = p
    if x.denominator == 1 and y.denominator == 1:
        return "%d,%d" % (x, y)
    return "%s,%s" % (x, y)


def main():
    lines = open("input.txt").read().splitlines()
    at, bad = solve(lines)
    print("stage: %d locations resolved, %d lines not understood"
          % (len(at), len(bad)), flush=True)
    print("Part 1:", fmt(at["SHOVEL"]) if "SHOVEL" in at
          else "SHOVEL could not be resolved", flush=True)
    if "X" in at:
        print("Part 2:", fmt(at["X"]), flush=True)
    elif "X" in set(t for t in " ".join(lines).split()):
        print("Part 2: X is named in the instructions but the constraints do "
              "not pin its coordinates down", flush=True)
    else:
        print("Part 2: no location named X in the instructions", flush=True)


if __name__ == "__main__":
    main()
