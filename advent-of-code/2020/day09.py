#!/usr/bin/env python3
"""AoC 2020 Day 9: Encoding Error."""
import sys


def main():
    nums = [int(l) for l in open("input.txt").read().split() if l.strip()]
    pre = 5 if len(nums) < 100 else 25
    bad = None
    for i in range(pre, len(nums)):
        window = nums[i - pre:i]
        if not any(nums[i] - w in window and nums[i] - w != w for w in window):
            if not any(window.count(nums[i] - w) >= 1 for w in window):
                bad = nums[i]
                break
    print("Part 1:", bad)
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total == bad and j > i:
                rng = nums[i:j + 1]
                print("Part 2:", min(rng) + max(rng))
                return
            if total > bad:
                break


if __name__ == "__main__":
    main()
