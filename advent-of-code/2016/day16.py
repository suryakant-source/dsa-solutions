"""Advent of Code 2016 Day 16: Dragon Checksum."""

SWAP = bytes.maketrans(b"01", b"10")
PAIR = bytes(0x31 if i == 0 else 0x30 for i in range(256))


def checksum(data):
    while len(data) % 2 == 0:
        a = data[0::2]
        b = data[1::2]
        x = (int.from_bytes(a, "big") ^ int.from_bytes(b, "big")).to_bytes(len(a), "big")
        data = x.translate(PAIR)
    return data.decode()


def fill(initial, length):
    data = initial.encode()
    while len(data) < length:
        data = data + b"0" + data[::-1].translate(SWAP)
    return checksum(data[:length])


def solve(text, lengths=(272, 35651584)):
    initial = text.strip()
    return fill(initial, lengths[0]), fill(initial, lengths[1])


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
