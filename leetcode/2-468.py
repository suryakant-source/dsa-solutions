# LeetCode 468. Validate IP Address
# https://leetcode.com/problems/validate-ip-address/
# Accepted as Suryakant_16 on 2026-12-12 10:34:57 IST (83/83 testcases)

class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        hexdigits = set('0123456789abcdefABCDEF')

        def is_ipv4(ip: str) -> bool:
            parts = ip.split('.')
            if len(parts) != 4:
                return False
            for p in parts:
                if not p or len(p) > 3:
                    return False
                if not p.isdigit():
                    return False
                if len(p) > 1 and p[0] == '0':
                    return False
                if int(p) > 255:
                    return False
            return True

        def is_ipv6(ip: str) -> bool:
            parts = ip.split(':')
            if len(parts) != 8:
                return False
            for p in parts:
                if not 1 <= len(p) <= 4:
                    return False
                for ch in p:
                    if ch not in hexdigits:
                        return False
            return True

        if is_ipv4(queryIP):
            return 'IPv4'
        if is_ipv6(queryIP):
            return 'IPv6'
        return 'Neither'
