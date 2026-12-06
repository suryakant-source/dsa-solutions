# LeetCode 306. Additive Number
# https://leetcode.com/problems/additive-number/
# Accepted as Suryakant_16 on 2026-12-06 13:29:06 IST (50/50 testcases)

class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)
        def ok(i: int, j: int) -> bool:
            a, b = num[:i], num[i:j]
            if (len(a) > 1 and a[0] == '0') or (len(b) > 1 and b[0] == '0'):
                return False
            s = num[j:]
            while s:
                c = str(int(a) + int(b))
                if not s.startswith(c):
                    return False
                s = s[len(c):]
                a, b = b, c
            return True
        for i in range(1, n):
            for j in range(i + 1, n):
                if n - j < max(i, j - i):
                    break
                if ok(i, j):
                    return True
        return False
