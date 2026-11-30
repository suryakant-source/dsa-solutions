# LeetCode 165. Compare Version Numbers
# https://leetcode.com/problems/compare-version-numbers/
# Accepted as Suryakant_16 on 2026-11-30 16:27:59 IST (91/91 testcases)

class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1 = [int(x) for x in version1.split(".")]
        v2 = [int(x) for x in version2.split(".")]
        for i in range(max(len(v1), len(v2))):
            a = v1[i] if i < len(v1) else 0
            b = v2[i] if i < len(v2) else 0
            if a < b:
                return -1
            if a > b:
                return 1
        return 0
