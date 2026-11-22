# LeetCode 57. Insert Interval
# https://leetcode.com/problems/insert-interval/
# Accepted as Suryakant_16 on 2026-11-22 10:37:37 IST (158/158 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        out = []
        i = 0
        n = len(intervals)
        while i < n and intervals[i][1] < newInterval[0]:
            out.append(intervals[i])
            i += 1
        s, e = newInterval
        while i < n and intervals[i][0] <= e:
            if intervals[i][0] < s:
                s = intervals[i][0]
            if intervals[i][1] > e:
                e = intervals[i][1]
            i += 1
        out.append([s, e])
        while i < n:
            out.append(intervals[i])
            i += 1
        return out
