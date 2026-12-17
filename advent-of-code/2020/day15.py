#!/usr/bin/env python3
"""AoC 2020 Day 15: Rambunctious Recitation."""
import sys


def speak(nums, target):
    last = {}
    for i, v in enumerate(nums[:-1]):
        last[v] = i
    cur = nums[-1]
    for turn in range(len(nums) - 1, target - 1):
        prev = last.get(cur)
        last[cur] = turn
        cur = 0 if prev is None else turn - prev
    return cur


def main():
    nums = [int(x) for x in open("input.txt").read().replace("\n", ",").split(",") if x.strip()]
    print("Part 1:", speak(nums, 2020))
    print("Part 2:", speak(nums, 30000000))


if __name__ == "__main__":
    main()
