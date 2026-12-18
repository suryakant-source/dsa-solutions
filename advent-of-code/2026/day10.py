"""Advent of Code 2026 Day 10: Icy Expanse.

Part 1: robots walk to shelters independently, so the cost of putting robot i
in shelter j is just a BFS distance, and the cheapest way to fill every shelter
with a different robot is a minimum-cost matching.  Part 2 broadcasts: one
instruction moves every robot that can move, so it is a shortest path over the
joint positions of the group rather than a sum of individual distances.
"""

import sys
from collections import deque

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def parse(text):
    regions, cur = [], []
    for line in text.splitlines():
        if line.strip():
            cur.append(line.rstrip("\n"))
        elif cur:
            regions.append(cur)
            cur = []
    if cur:
        regions.append(cur)
    return regions


def analyse(region):
    H = len(region)
    W = max(len(r) for r in region)
    grid = [r.ljust(W, "#") for r in region]
    robots, shelters = [], []
    for r in range(H):
        for c in range(W):
            if grid[r][c] == "@":
                robots.append((r, c))
            elif grid[r][c] == "S":
                shelters.append((r, c))
    return grid, H, W, robots, shelters


def walkable(ch):
    return ch != "#"


def distances(grid, H, W, src):
    dist = {src: 0}
    dq = deque([src])
    while dq:
        r, c = dq.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and walkable(grid[nr][nc]) and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                dq.append((nr, nc))
    return dist


def min_cost_matching(cost, nrobots, nshelters):
    """Successive shortest paths with Bellman-Ford; small graphs."""
    N = 2 + nrobots + nshelters
    S, T = 0, N - 1
    graph = [[] for _ in range(N)]

    def add(u, v, cap, w):
        graph[u].append([v, cap, w, len(graph[v])])
        graph[v].append([u, 0, -w, len(graph[u]) - 1])

    for i in range(nrobots):
        add(S, 1 + i, 1, 0)
    for j in range(nshelters):
        add(1 + nrobots + j, T, 1, 0)
    INF = float("inf")
    for i in range(nrobots):
        for j in range(nshelters):
            if cost[i][j] < INF:
                add(1 + i, 1 + nrobots + j, 1, cost[i][j])
    flow = 0
    total = 0
    while True:
        dist = [INF] * N
        dist[S] = 0
        prev = [None] * N
        for _ in range(N):
            upd = False
            for u in range(N):
                if dist[u] == INF:
                    continue
                for ei, e in enumerate(graph[u]):
                    v, cap, w, _ = e
                    if cap > 0 and dist[u] + w < dist[v]:
                        dist[v] = dist[u] + w
                        prev[v] = (u, ei)
                        upd = True
            if not upd:
                break
        if dist[T] == INF:
            break
        v = T
        while v != S:
            u, ei = prev[v]
            e = graph[u][ei]
            e[1] -= 1
            graph[v][e[3]][1] += 1
            v = u
        flow += 1
        total += dist[T]
    if flow != nrobots:
        return None
    return total


def solve_part1(regions):
    total = 1
    for idx, region in enumerate(regions):
        grid, H, W, robots, shelters = analyse(region)
        INF = float("inf")
        cost = []
        for (rr, rc) in robots:
            d = distances(grid, H, W, (rr, rc))
            cost.append([d.get(s, INF) for s in shelters])
        best = min_cost_matching(cost, len(robots), len(shelters))
        print("stage: region %d: %d robots, %d shelters -> %s"
              % (idx, len(robots), len(shelters), best), flush=True)
        if best is None:
            return None
        total *= best
    return total


def step(positions, grid, H, W, d):
    """One broadcast instruction: every robot that can move does."""
    dr, dc = d
    movers = set()
    for (r, c) in positions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < H and 0 <= nc < W and walkable(grid[nr][nc]):
            movers.add((r, c))
    new = []
    for (r, c) in positions:
        new.append((r + dr, c + dc) if (r, c) in movers else (r, c))
    if len(set(new)) != len(new):
        dup = set(p for p in new if new.count(p) > 1)
        fixed = [(r, c) if new[i] in dup else new[i] for i, (r, c) in enumerate(positions)]
        new = fixed
        if len(set(new)) != len(new):
            return None
    return frozenset(new)


def nearest_shelter_dist(grid, H, W, shelters):
    """Distance from every cell to the closest shelter."""
    dist = {}
    dq = deque()
    for s0 in shelters:
        dist[s0] = 0
        dq.append(s0)
    while dq:
        r, c = dq.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and walkable(grid[nr][nc]) and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                dq.append((nr, nc))
    return dist


def solve_part2_region_astar(grid, H, W, robots, shelters, budget=300000):
    import heapq
    goal = set(shelters)
    near = nearest_shelter_dist(grid, H, W, shelters)
    big = 10 ** 6
    start = frozenset(robots)
    if start <= goal:
        return 0

    def h(state):
        return max(near.get(p, big) for p in state)

    h0 = h(start)
    if h0 >= big:
        return None
    seen = {start: 0}
    pq = [(h0, 0, start)]
    expanded = 0
    while pq:
        f, g, state = heapq.heappop(pq)
        if seen.get(state, 10 ** 9) < g:
            continue
        expanded += 1
        if expanded > budget:
            return None
        for d in DIRS:
            nxt = step(list(state), grid, H, W, d)
            if nxt is None:
                continue
            ng = g + 1
            if seen.get(nxt, 10 ** 9) <= ng:
                continue
            if nxt <= goal:
                return ng
            seen[nxt] = ng
            heapq.heappush(pq, (ng + h(nxt), ng, nxt))
    return None


def solve_part2_region(grid, H, W, robots, shelters):
    goal = set(shelters)
    start = frozenset(robots)
    if start <= goal:
        return 0
    seen = {start}
    dq = deque([(start, 0)])
    while dq:
        state, dist = dq.popleft()
        for d in DIRS:
            nxt = step(list(state), grid, H, W, d)
            if nxt is None or nxt in seen:
                continue
            if nxt <= goal:
                return dist + 1
            seen.add(nxt)
            dq.append((nxt, dist + 1))
    return None


def main():
    regions = parse(open("input.txt").read())
    print("stage: %d regions" % len(regions), flush=True)
    p1 = solve_part1(regions)
    print("Part 1:", p1, flush=True)
    total = 1
    for idx, region in enumerate(regions):
        grid, H, W, robots, shelters = analyse(region)
        v = solve_part2_region_astar(grid, H, W, robots, shelters)
        if v is None:
            v = solve_part2_region(grid, H, W, robots, shelters)
        print("stage: region %d broadcast -> %s" % (idx, v), flush=True)
        if v is None:
            print("Part 2: a region has no broadcast solution", flush=True)
            return
        total *= v
    print("Part 2:", total, flush=True)


if __name__ == "__main__":
    main()
