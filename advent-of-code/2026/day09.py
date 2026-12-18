"""Advent of Code 2026 Day 9: Peaceful Parlor.

Every trace connects in exactly two directions and a connection must be mutual,
so a damaged tile can only be a shape whose two connections point at neighbours
that can connect back, and whose two blank sides point at neighbours that are
not forced to connect.  Narrowing each tile that way until nothing changes is
part 1.

Part 2 needs the assignment where the whole board is one closed loop, which is
a search.  It branches on the most constrained tile, re-runs the same narrowing
after every branch, and prunes any branch that closes a cycle before every
trace is in it.
"""

U, D, L, R = "U", "D", "L", "R"
STEP = {U: (-1, 0), D: (1, 0), L: (0, -1), R: (0, 1)}
OPP = {U: D, D: U, L: R, R: L}
ALL = (U, D, L, R)
TILES = {"|": (U, D), "-": (L, R), "F": (D, R), "7": (D, L), "L": (U, R), "J": (U, L)}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
LINK = {t: frozenset(v) for t, v in TILES.items()}
CAP = 3000000


def parse(text):
    return [ln for ln in text.splitlines() if ln.strip()]


def build(rows):
    H = len(rows)
    W = max(len(r) for r in rows)
    rows = [r.ljust(W, "#") for r in rows]
    cand = [[None] * W for _ in range(H)]
    for r in range(H):
        for c in range(W):
            ch = rows[r][c]
            if ch == "#":
                continue
            if ch == ".":
                cand[r][c] = set(TILES)
            elif ch in TILES:
                cand[r][c] = {ch}
            else:
                raise ValueError("bad tile %r at %d,%d" % (ch, r, c))
    return cand, H, W


def connects(t, d):
    return d in LINK[t]


def propagate(cand, H, W):
    changed = True
    while changed:
        changed = False
        for r in range(H):
            for c in range(W):
                cur = cand[r][c]
                if cur is None or len(cur) == 1:
                    continue
                drop = []
                for t in cur:
                    ok = True
                    for d in ALL:
                        nr, nc = r + STEP[d][0], c + STEP[d][1]
                        inside = 0 <= nr < H and 0 <= nc < W
                        n = cand[nr][nc] if inside else None
                        if d in LINK[t]:
                            if n is None or not any(connects(u, OPP[d]) for u in n):
                                ok = False
                                break
                        else:
                            if n is not None and all(connects(u, OPP[d]) for u in n):
                                ok = False
                                break
                    if not ok:
                        drop.append(t)
                if drop:
                    cur -= set(drop)
                    changed = True
                    if not cur:
                        return False
    return True


def cost_of(cand, H, W):
    total = 0
    for r in range(H):
        for c in range(W):
            cur = cand[r][c]
            if cur is not None and len(cur) == 1:
                total += COST[next(iter(cur))] * (1 + r + 1000 * c)
    return total


def loop_ok(cand, H, W, cells, idx):
    n = len(cells)
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (r, c) in cells:
        cur = cand[r][c]
        if len(cur) != 1:
            # still undecided: it must keep at least two directions open
            open_dirs = set()
            for t in cur:
                open_dirs |= LINK[t]
            if len(open_dirs) < 2:
                return False
            continue
        t = next(iter(cur))
        for d in LINK[t]:
            nr, nc = r + STEP[d][0], c + STEP[d][1]
            if not (0 <= nr < H and 0 <= nc < W) or cand[nr][nc] is None:
                return False
            nb = cand[nr][nc]
            if not any(connects(u, OPP[d]) for u in nb):
                return False
            if (nr, nc) < (r, c):
                continue
            if len(nb) == 1 and OPP[d] in LINK[next(iter(nb))]:
                a, b = find(idx[(r, c)]), find(idx[(nr, nc)])
                if a == b:
                    if size[a] != n:
                        return False
                else:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
    return True


def single_loop(cand, H, W, cells):
    start = cells[0]
    seen = set()
    prev = None
    cur = start
    while True:
        seen.add(cur)
        r, c = cur
        t = next(iter(cand[r][c]))
        nxt = [(r + STEP[d][0], c + STEP[d][1]) for d in LINK[t]
               if (r + STEP[d][0], c + STEP[d][1]) != prev]
        if not nxt:
            return False
        prev, cur = cur, nxt[0]
        if cur == start:
            return len(seen) == len(cells)
        if cur in seen:
            return False


def solve_part2(cand, H, W, stats):
    cells = [(r, c) for r in range(H) for c in range(W) if cand[r][c] is not None]
    idx = {rc: i for i, rc in enumerate(cells)}
    stack = [cand]
    while stack:
        stats[0] += 1
        if stats[0] > CAP:
            raise RuntimeError("loop search did not finish within %d branches" % CAP)
        cur = stack.pop()
        if not propagate(cur, H, W):
            continue
        if not loop_ok(cur, H, W, cells, idx):
            continue
        best = None
        for (r, c) in cells:
            k = len(cur[r][c])
            if k > 1 and (best is None or k < best[0]):
                best = (k, r, c)
        if best is None:
            if single_loop(cur, H, W, cells):
                return cur
            continue
        _, r, c = best
        for t in sorted(cur[r][c]):
            nxt = [[None if v is None else set(v) for v in row] for row in cur]
            nxt[r][c] = {t}
            stack.append(nxt)
    return None


def main():
    rows = parse(open("input.txt").read())
    cand, H, W = build(rows)
    print("stage: board %dx%d, %d trace tiles"
          % (H, W, sum(1 for r in range(H) for c in range(W) if cand[r][c] is not None)),
          flush=True)
    if not propagate(cand, H, W):
        print("stage: the board has no consistent assignment")
        return
    known = sum(1 for r in range(H) for c in range(W) if cand[r][c] and len(cand[r][c]) == 1)
    print("stage: %d tiles forced" % known, flush=True)
    print("Part 1:", cost_of(cand, H, W), flush=True)
    stats = [0]
    try:
        full = solve_part2(cand, H, W, stats)
    except RuntimeError as exc:
        print("stage: %s" % exc, flush=True)
        return
    if full is None:
        print("Part 2: no single closed loop found", flush=True)
        return
    print("stage: loop found after %d branches" % stats[0], flush=True)
    print("Part 2:", cost_of(full, H, W), flush=True)


if __name__ == "__main__":
    main()
