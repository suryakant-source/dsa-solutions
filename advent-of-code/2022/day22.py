#!/usr/bin/env python3
"""AoC 2022 Day 22: Monkey Map.

Part 1 wraps around the flat map edges. Part 2 treats the map as the net of a
cube, so walking off an edge continues on the adjacent face with the same
physical direction.

The cube is built by folding the net: every face gets a 3D frame (outward
normal n, right r, down d) and a centre, all in integer arithmetic scaled so
one cell is 2 units. Crossing an edge is then geometry, not a lookup table,
so any net shape works.
"""
import sys

FACING = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up (di, dj)


def parse(text):
    lines = text.split("\n")
    while lines and not lines[-1].strip():
        lines.pop()
    path = lines[-1].strip()
    grid = lines[:-1]
    while grid and not grid[-1].strip():
        grid.pop()
    width = max(len(r) for r in grid)
    grid = [r.ljust(width) for r in grid]
    steps = []
    num = ""
    for ch in path:
        if ch.isdigit():
            num += ch
        else:
            steps.append((int(num), ch))
            num = ""
    if num:
        steps.append((int(num), None))
    return grid, steps


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def neg(a):
    return (-a[0], -a[1], -a[2])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def scale(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def find_face_size(grid):
    h, w = len(grid), max(len(r) for r in grid)
    best = None
    for d in range(min(h, w), 0, -1):
        if h % d or w % d:
            continue
        br, bc = h // d, w // d
        faces = []
        ok = True
        for a in range(br):
            for b in range(bc):
                cells = [grid[a * d + i][b * d + j] for i in range(d) for j in range(d)]
                if all(c == " " for c in cells):
                    continue
                if any(c == " " for c in cells):
                    ok = False
                    break
                faces.append((a, b))
            if not ok:
                break
        if ok and len(faces) == 6:
            best = (d, faces)
            break
    return best


def build_cube(grid, n, blocks):
    """Assign each net block a 3D frame and centre by folding the net."""
    ids = {b: k for k, b in enumerate(blocks)}
    frame = {}
    start = blocks[0]
    frame[start] = ((0, 0, -1), (1, 0, 0), (0, 1, 0), (0, 0, 0))
    queue = [start]
    while queue:
        b = queue.pop(0)
        nrm, r, d, c2 = frame[b]
        a, col = b
        for diridx, (da, db) in enumerate([(0, 1), (1, 0), (0, -1), (-1, 0)]):
            nb = (a + da, col + db)
            if nb not in ids or nb in frame:
                continue
            if diridx == 0:      # move +col: rotate about d
                n2, r2, d2, step = r, neg(nrm), d, r
            elif diridx == 2:    # move -col
                n2, r2, d2, step = neg(r), nrm, d, neg(r)
            elif diridx == 1:    # move +row: rotate about r
                n2, r2, d2, step = d, r, neg(nrm), d
            else:                # move -row
                n2, r2, d2, step = neg(d), r, nrm, neg(d)
            c2n = add(add(c2, scale(step, n)), scale(neg(nrm), n))
            frame[nb] = (n2, r2, d2, c2n)
            queue.append(nb)
    return frame


class Cube:
    def __init__(self, grid, n, blocks, frame):
        self.n = n
        self.grid = grid
        self.blocks = blocks
        self.frame = frame
        self.pos_of = {}
        for b in blocks:
            self.pos_of[b] = (b[0] * n, b[1] * n)  # top-left in grid coords
        self.face_of = {}
        for b in blocks:
            for i in range(n):
                for j in range(n):
                    self.face_of[(b[0] * n + i, b[1] * n + j)] = b
        self.neighbours = {}
        for b in blocks:
            a, col = b
            for diridx, (da, db) in enumerate([(0, 1), (1, 0), (0, -1), (-1, 0)]):
                nb = (a + da, col + db)
                self.neighbours[(b, diridx)] = nb if nb in self.face_of.values() else None

    def p2(self, b, i, j):
        nrm, r, d, c2 = self.frame[b]
        return add(add(c2, scale(r, 2 * j - (self.n - 1))), scale(d, 2 * i - (self.n - 1)))

    def wrap(self, b, facing, i, j):
        """Leave cell (i,j) of face b heading `facing`; return (face,i,j,facing)."""
        nrm, r, d, c2 = self.frame[b]
        dir3 = [r, d, neg(r), neg(d)][facing]
        edge_mid = add(self.p2(b, i, j), dir3)
        nb = None
        a, col = b
        da, db = FACING[facing]
        cand = (a + da, col + db)
        if cand in self.frame:
            nb = cand
        if nb is None:
            for other in self.frame:
                if other != b:
                    n2, r2, d2, c22 = self.frame[other]
                    if dot(add(edge_mid, neg(c22)), n2) == 0:
                        t1 = dot(add(edge_mid, neg(c22)), r2)
                        t2 = dot(add(edge_mid, neg(c22)), d2)
                        if abs(t1) <= self.n and abs(t2) <= self.n:
                            nb = other
                            break
        n2, r2, d2, c22 = self.frame[nb]
        for u in (r2, neg(r2), d2, neg(d2)):
            dest = add(edge_mid, u)
            rel = add(dest, neg(c22))
            t1 = dot(rel, r2)
            t2 = dot(rel, d2)
            if abs(t1) <= self.n - 1 and abs(t2) <= self.n - 1:
                j2 = (t1 + (self.n - 1)) // 2
                i2 = (t2 + (self.n - 1)) // 2
                if u == r2:
                    f2 = 0
                elif u == d2:
                    f2 = 1
                elif u == neg(r2):
                    f2 = 2
                else:
                    f2 = 3
                return nb, i2, j2, f2
        raise RuntimeError("no landing cell")


def walk_flat(grid, steps):
    h = len(grid)
    w = max(len(r) for r in grid)
    r = 0
    c = next(j for j in range(w) if grid[0][j] != " ")
    facing = 0
    for count, turn in steps:
        di, dj = FACING[facing]
        for _ in range(count):
            nr, nc = r, c
            while True:
                nr = (nr + di) % h
                nc = (nc + dj) % w
                if grid[nr][nc] != " ":
                    break
            if grid[nr][nc] == "#":
                break
            r, c = nr, nc
        if turn == "R":
            facing = (facing + 1) % 4
        elif turn == "L":
            facing = (facing + 3) % 4
    return 1000 * (r + 1) + 4 * (c + 1) + facing


def walk_cube(grid, steps, n, blocks, frame):
    cube = Cube(grid, n, blocks, frame)
    face = blocks[0]
    i = j = 0
    # top-left cell of the starting face is the start (first non-space cell)
    a, b = face
    r0 = a * n
    c0 = b * n
    i = 0
    j = next(jj for jj in range(n) if grid[r0][c0 + jj] != " ")
    facing = 0
    for count, turn in steps:
        for _ in range(count):
            ni = i + FACING[facing][0]
            nj = j + FACING[facing][1]
            if 0 <= ni < n and 0 <= nj < n:
                gr = a * n + ni
                gc = b * n + nj
                if grid[gr][gc] == "#":
                    break
                i, j = ni, nj
            else:
                nf, ni2, nj2, nfacing = cube.wrap(face, facing, i, j)
                na, nb = nf
                if grid[na * n + ni2][nb * n + nj2] == "#":
                    break
                face, i, j, facing = nf, ni2, nj2, nfacing
                a, b = na, nb
        if turn == "R":
            facing = (facing + 1) % 4
        elif turn == "L":
            facing = (facing + 3) % 4
    return 1000 * (a * n + i + 1) + 4 * (b * n + j + 1) + facing


def main():
    grid, steps = parse(open("input.txt").read())
    print("Part 1:", walk_flat(grid, steps))
    n, blocks = find_face_size(grid)
    frame = build_cube(grid, n, blocks)
    print("Part 2:", walk_cube(grid, steps, n, blocks, frame))


if __name__ == "__main__":
    main()
