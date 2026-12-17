"""Advent of Code 2018 Day 14: Chocolate Charts."""


def solve(text, extra=10):
    target = text.strip()
    wanted = int(target)
    scores = [3, 7]
    a, b = 0, 1
    while len(scores) < wanted + extra:
        total = scores[a] + scores[b]
        if total >= 10:
            scores.append(total // 10)
        scores.append(total % 10)
        a = (a + 1 + scores[a]) % len(scores)
        b = (b + 1 + scores[b]) % len(scores)
    part1 = "".join(str(d) for d in scores[wanted:wanted + extra])

    scores = [3, 7]
    a, b = 0, 1
    n = len(target)
    while True:
        total = scores[a] + scores[b]
        if total >= 10:
            scores.append(total // 10)
        scores.append(total % 10)
        a = (a + 1 + scores[a]) % len(scores)
        b = (b + 1 + scores[b]) % len(scores)
        if len(scores) >= n + 1:
            tail = "".join(str(d) for d in scores[-n - 1:])
            index = tail.find(target)
            if index != -1:
                return part1, len(scores) - n - 1 + index


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
