#!/usr/bin/env python3
"""AoC 2021 Day 3: Binary Diagnostic."""
import sys


def main():
    nums = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    bits = len(nums[0])
    gamma = ""
    for i in range(bits):
        ones = sum(1 for n in nums if n[i] == "1")
        gamma += "1" if ones > len(nums) - ones else "0"
    eps = "".join("1" if c == "0" else "0" for c in gamma)
    print("Part 1:", int(gamma, 2) * int(eps, 2))

    def filter_by(keep_one):
        cand = list(nums)
        for i in range(bits):
            if len(cand) == 1:
                break
            ones = sum(1 for n in cand if n[i] == "1")
            zeros = len(cand) - ones
            if keep_one:
                want = "1" if ones >= zeros else "0"
            else:
                want = "0" if zeros <= ones else "1"
            cand = [n for n in cand if n[i] == want]
        return int(cand[0], 2)

    print("Part 2:", filter_by(True) * filter_by(False))


if __name__ == "__main__":
    main()
