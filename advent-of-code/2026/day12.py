"""Advent of Code 2026 Day 12: Unfathomable Workshop.

The puzzle text: "Start with a recursive deployment of room T, perform a total
of eight recursive expansions, and then deploy every room on your resulting map
in mundane mode. Then, what is the fewest steps required to get from any empty
space in the leftmost column to any empty space in the rightmost column?"

The fully expanded map is 19^10 cells on a side, so it is never built.  Every
room has one opening at the middle of each wall, so adjacent openings line up,
and a region of the map can be summarised by four numbers: the distance between
the middles of its four walls.  A region is then a four-port device, and a 19x19
grid of devices is composed with a shortest path over (device, port) nodes.

The fact that makes it collapse: a 19x19 block of the expanded name grid is
exactly one room's name grid deployed, so every block at every level is one of
the 36 room types.  The set of possible summaries stays at 36 and each level
costs 36 compositions rather than 19 to the 2k.
"""

import heapq
import re

R = 19          # room side; reset from the input in main()
PORTS = "LRTB"
STEP = {"L": (0, -1), "R": (0, 1), "T": (-1, 0), "B": (1, 0)}
OPP = {"L": "R", "R": "L", "T": "B", "B": "T"}


def parse(path):
    """Read the schematic.  The room side is taken from the data, not assumed."""
    global R
    lines = open(path).read().split('\n')
    rooms = {}
    i = 0
    while i < len(lines):
        m = re.match(r'^Room "(.+)":$', lines[i])
        if not m:
            i += 1
            continue
        name = m.group(1)
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        side = len(lines[j].strip())
        names = [l.strip() for l in lines[j:j + side]]
        j += side
        while j < len(lines) and not lines[j].strip():
            j += 1
        walls = [l.strip() for l in lines[j:j + side]]
        j += side
        if len(names) != side or len(walls) != side:
            raise ValueError("room %r is not a square %d grid" % (name, side))
        rooms[name] = (names, walls)
        R = side
        i = j
    return rooms


def room_table(walls):
    doors = {"L": (R // 2, 0), "R": (R // 2, R - 1),
             "T": (0, R // 2), "B": (R - 1, R // 2)}
    table = {}
    for p, src in doors.items():
        dist = {src: 0}
        dq = [src]
        while dq:
            r, c = dq.pop(0)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < R and 0 <= nc < R and walls[nr][nc] == '.' and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    dq.append((nr, nc))
        for q, dst in doors.items():
            table[(p, q)] = dist.get(dst, -1)
    return table


def compose(tables, S=None):
    S = S or R

    def dijkstra(src):
        dist = {src: 0}
        pq = [(0, src)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist.get(u, 1 << 62):
                continue
            i, j, p = u
            t = tables[i * S + j]
            for q in PORTS:
                w = t[(p, q)]
                if w >= 0:
                    nd = d + w
                    if nd < dist.get((i, j, q), 1 << 62):
                        dist[(i, j, q)] = nd
                        heapq.heappush(pq, (nd, (i, j, q)))
            di, dj = STEP[p]
            ni, nj = i + di, j + dj
            if 0 <= ni < S and 0 <= nj < S:
                nd = d + 1
                key = (ni, nj, OPP[p])
                if nd < dist.get(key, 1 << 62):
                    dist[key] = nd
                    heapq.heappush(pq, (nd, key))
        return dist

    mid = S // 2
    centres = {"L": (mid, 0, "L"), "R": (mid, S - 1, "R"),
               "T": (0, mid, "T"), "B": (S - 1, mid, "B")}
    out = {}
    for p, src in centres.items():
        d = dijkstra(src)
        for q, dst in centres.items():
            out[(p, q)] = d.get(dst, -1)
    return out


def sig(t):
    return tuple(t[(p, q)] for p in PORTS for q in PORTS)


def main():
    global R
    rooms = parse("input.txt")
    R = len(next(iter(rooms.values()))[0][0])
    base = {r: room_table(rooms[r][1]) for r in rooms}
    level = dict(base)
    print("stage: %d rooms, room side %d, %d distinct room summaries"
          % (len(base), R, len({sig(t) for t in base.values()})), flush=True)
    for step in range(1, 10):
        nxt = {}
        for r in rooms:
            grid = rooms[r][0]
            nxt[r] = compose([level[grid[i][j]] for i in range(R) for j in range(R)], S=R)
        level = nxt
        print("stage: level %d: %d distinct summaries, T left-to-right = %s"
              % (step, len({sig(t) for t in level.values()}), level["T"][("L", "R")]),
              flush=True)
    print("Part 1:", level["T"][("L", "R")], flush=True)


def self_test(path="day12_example.txt"):
    """Reproduce every number the puzzle text states for its own example."""
    global R
    rooms = parse(path)
    level = {r: room_table(rooms[r][1]) for r in rooms}
    want = {1: 40, 2: 222, 3: 1168, 4: 6006, 9: 19472200}
    got = {}
    for step in range(1, 10):
        level = {r: compose([level[rooms[r][0][i][j]] for i in range(R) for j in range(R)], S=R)
                 for r in rooms}
        got[step] = level["T"][("L", "R")]
    ok = all(got[k] == v for k, v in want.items())
    print("stage: self test %s" % ("PASSED" if ok else "FAILED"), flush=True)
    for k in sorted(want):
        print("   level %d: got %d, text says %d" % (k, got[k], want[k]), flush=True)
    return ok


if __name__ == "__main__":
    import sys
    if "--self-test" in sys.argv:
        raise SystemExit(0 if self_test() else 1)
    main()
