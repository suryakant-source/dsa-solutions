"""Advent of Code 2016 Day 14: One-Time Pad."""

import hashlib


def hash_stream(salt, stretch):
    cache = {}

    def get(index):
        if index not in cache:
            h = hashlib.md5((salt + str(index)).encode()).hexdigest()
            for _ in range(stretch):
                h = hashlib.md5(h.encode()).hexdigest()
            cache[index] = h
        return cache[index]

    return get


def first_triple(h):
    for i in range(len(h) - 2):
        if h[i] == h[i + 1] == h[i + 2]:
            return h[i]
    return None


def nth_key(salt, stretch, count=64):
    get = hash_stream(salt, stretch)
    found = 0
    index = 0
    while True:
        ch = first_triple(get(index))
        if ch is not None:
            wanted = ch * 5
            if any(wanted in get(index + step) for step in range(1, 1001)):
                found += 1
                if found == count:
                    return index
        index += 1


def solve(text, stretch=2016):
    salt = text.strip()
    return nth_key(salt, 0), nth_key(salt, stretch)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
