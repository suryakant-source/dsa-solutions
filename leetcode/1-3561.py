# LeetCode 3561. Resulting String After Adjacent Removals
# https://leetcode.com/problems/resulting-string-after-adjacent-removals/
# Accepted as Suryakant_16 on 2026-12-05 07:24:29 IST (919/919 testcases)

class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for ch in s:
            if st:
                d = abs(ord(st[-1]) - ord(ch))
                if d == 1 or d == 25:
                    st.pop()
                    continue
            st.append(ch)
        return "".join(st)
