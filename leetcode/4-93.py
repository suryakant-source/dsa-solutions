# LeetCode 93. Restore IP Addresses
# https://leetcode.com/problems/restore-ip-addresses/
# Accepted as Suryakant_16 on 2026-11-25 16:33:16 IST (146/146 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List

class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res = []
        n = len(s)

        def bt(start, parts):
            if len(parts) == 4:
                if start == n:
                    res.append('.'.join(parts))
                return
            for l in range(1, 4):
                if start + l > n:
                    break
                seg = s[start:start+l]
                if l > 1 and seg[0] == '0':
                    break
                if int(seg) > 255:
                    break
                bt(start + l, parts + [seg])

        bt(0, [])
        return res
