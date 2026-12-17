#!/usr/bin/env python3
"""AoC 2021 Day 23: Amphipod."""
import heapq
import sys

COST = {"A": 1, "B": 10, "C": 100, "D": 1000}
ROOM_OF = {"A": 0, "B": 1, "C": 2, "D": 3}
HALL_IDX = [2 + 2 * r for r in range(4)]


def solve(rooms, depth):
    start = ("." * 11, tuple(tuple(r) for r in rooms))
    goal_rooms = tuple(tuple("ABCD"[r] for _ in range(depth)) for r in range(4))
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, state = heapq.heappop(pq)
        if d > dist.get(state, 1 << 60):
            continue
        hall, rooms = state
        if rooms == goal_rooms and hall == "." * 11:
            return d
        for r in range(4):
            room = rooms[r]
            top = None
            for i in range(depth):
                if room[i] != ".":
                    top = i
                    break
            if top is None:
                continue
            ch = room[top]
            if ROOM_OF[ch] == r and all(room[j] in (ch, ".") for j in range(top, depth)):
                continue
            e = HALL_IDX[r]
            reach = []
            for h in range(e, -1, -1):
                if hall[h] != ".":
                    break
                reach.append(h)
            for h in range(e + 1, 11):
                if hall[h] != ".":
                    break
                reach.append(h)
            for h in reach:
                if h in HALL_IDX:
                    continue
                steps = (top + 1) + abs(h - e)
                new_room = list(room)
                new_room[top] = "."
                new_rooms = list(rooms)
                new_rooms[r] = tuple(new_room)
                ns = (hall[:h] + ch + hall[h + 1:], tuple(new_rooms))
                nd = d + steps * COST[ch]
                if nd < dist.get(ns, 1 << 60):
                    dist[ns] = nd
                    heapq.heappush(pq, (nd, ns))
        for h in range(11):
            ch = hall[h]
            if ch == ".":
                continue
            r = ROOM_OF[ch]
            room = rooms[r]
            if any(c not in (ch, ".") for c in room) or "." not in room:
                continue
            e = HALL_IDX[r]
            lo, hi = min(h, e), max(h, e)
            if any(hall[x] != "." for x in range(lo, hi + 1) if x != h):
                continue
            depth_idx = max(i for i in range(depth) if room[i] == ".")
            steps = abs(h - e) + depth_idx + 1
            new_room = list(room)
            new_room[depth_idx] = ch
            new_rooms = list(rooms)
            new_rooms[r] = tuple(new_room)
            ns = (hall[:h] + "." + hall[h + 1:], tuple(new_rooms))
            nd = d + steps * COST[ch]
            if nd < dist.get(ns, 1 << 60):
                dist[ns] = nd
                heapq.heappush(pq, (nd, ns))
    return None


def main():
    lines = [l for l in open("input.txt").read().splitlines() if l.strip()]
    room_lines = lines[2:-1]

    def parse(ls):
        return [tuple(l[3 + 2 * r] for l in ls) for r in range(4)]

    print("Part 1:", solve(parse(room_lines), len(room_lines)))
    extra = ["  #D#C#B#A#", "  #D#B#A#C#"]
    print("Part 2:", solve(parse([room_lines[0]] + extra + [room_lines[1]]), 4))


if __name__ == "__main__":
    main()
