# LeetCode 166. Fraction to Recurring Decimal
# https://leetcode.com/problems/fraction-to-recurring-decimal/
# Accepted as Suryakant_16 on 2026-12-01 10:28:27 IST (42/42 testcases)

class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        sign = "-" if (numerator < 0) != (denominator < 0) else ""
        n, d = abs(numerator), abs(denominator)
        whole, rem = divmod(n, d)
        out = sign + str(whole)
        if rem == 0:
            return out
        out += "."
        seen = {}
        frac = []
        while rem:
            if rem in seen:
                frac.insert(seen[rem], "(")
                frac.append(")")
                break
            seen[rem] = len(frac)
            rem *= 10
            frac.append(str(rem // d))
            rem %= d
        return out + "".join(frac)
