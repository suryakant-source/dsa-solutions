#!/usr/bin/env python3
"""AoC 2021 Day 16: Packet Decoder."""
import sys


def parse(bits, i):
    ver = int(bits[i:i + 3], 2)
    typ = int(bits[i + 3:i + 6], 2)
    i += 6
    if typ == 4:
        val = 0
        while True:
            chunk = bits[i:i + 5]
            i += 5
            val = val * 16 + int(chunk[1:], 2)
            if chunk[0] == "0":
                break
        return i, ver, val
    lt = bits[i]
    i += 1
    values = []
    vsum = ver
    if lt == "0":
        ln = int(bits[i:i + 15], 2)
        i += 15
        end = i + ln
        while i < end:
            i, v, val = parse(bits, i)
            vsum += v
            values.append(val)
    else:
        cnt = int(bits[i:i + 11], 2)
        i += 11
        for _ in range(cnt):
            i, v, val = parse(bits, i)
            vsum += v
            values.append(val)
    if typ == 0:
        val = sum(values)
    elif typ == 1:
        val = 1
        for v in values:
            val *= v
    elif typ == 2:
        val = min(values)
    elif typ == 3:
        val = max(values)
    elif typ == 5:
        val = 1 if values[0] > values[1] else 0
    elif typ == 6:
        val = 1 if values[0] < values[1] else 0
    else:
        val = 1 if values[0] == values[1] else 0
    return i, vsum, val


def main():
    hexs = "".join(open("input.txt").read().split())
    bits = "".join(bin(int(ch, 16))[2:].zfill(4) for ch in hexs)
    _, vsum, value = parse(bits, 0)
    print("Part 1:", vsum)
    print("Part 2:", value)


if __name__ == "__main__":
    main()
