"""Advent of Code 2018 Day 25: Four-Dimensional Adventure."""


def solve(text):
    points = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        points.append(tuple(int(v) for v in line.split(",")))
    parent = list(range(len(points)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            if sum(abs(a - b) for a, b in zip(points[i], points[j])) <= 3:
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[ri] = rj
    return len({find(i) for i in range(len(points))}), "single-part puzzle"


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
