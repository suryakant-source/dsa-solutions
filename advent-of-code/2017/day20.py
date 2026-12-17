"""Advent of Code 2017 Day 20: Particle Swarm."""

import re


def parse(text):
    particles = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        nums = [int(v) for v in re.findall(r"-?\d+", line)]
        particles.append((tuple(nums[0:3]), tuple(nums[3:6]), tuple(nums[6:9])))
    return particles


def solve(text, ticks=1000):
    particles = parse(text)
    positions = [list(p[0]) for p in particles]
    velocities = [list(p[1]) for p in particles]
    accelerations = [p[2] for p in particles]

    def tick():
        for i in range(len(positions)):
            ax, ay, az = accelerations[i]
            velocities[i][0] += ax
            velocities[i][1] += ay
            velocities[i][2] += az
            positions[i][0] += velocities[i][0]
            positions[i][1] += velocities[i][1]
            positions[i][2] += velocities[i][2]

    def dist(i):
        x, y, z = positions[i]
        return abs(x) + abs(y) + abs(z)

    part1 = None
    for _ in range(ticks):
        tick()
    part1 = min(range(len(positions)), key=dist)

    # Part 2: reset and remove collisions as we go.
    positions = [list(p[0]) for p in particles]
    velocities = [list(p[1]) for p in particles]
    alive = set(range(len(positions)))
    for _ in range(ticks):
        tick()
        by_position = {}
        for i in alive:
            key = tuple(positions[i])
            by_position.setdefault(key, []).append(i)
        for group in by_position.values():
            if len(group) > 1:
                for i in group:
                    alive.discard(i)
    return part1, len(alive)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
