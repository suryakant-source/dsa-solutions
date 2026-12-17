"""Advent of Code 2016 Day 9: Explosives in Cyberspace."""


def decompressed_length(s, recurse):
    total = 0
    i = 0
    n = len(s)
    while i < n:
        if s[i] == "(":
            j = s.index(")", i)
            take, times = (int(v) for v in s[i + 1:j].split("x"))
            start = j + 1
            if recurse:
                total += times * decompressed_length(s[start:start + take], True)
            else:
                total += take * times
            i = start + take
        else:
            total += 1
            i += 1
    return total


def solve(text):
    data = "".join(text.split())
    return decompressed_length(data, False), decompressed_length(data, True)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
