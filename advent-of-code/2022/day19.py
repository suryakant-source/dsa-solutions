#!/usr/bin/env python3
"""AoC 2022 Day 19: Not Enough Minerals."""
import re
import sys
from functools import lru_cache


def geodes(bp, total_time):
    (ore_ore, _, _), (clay_ore, _, _), (obs_ore, obs_clay, _), (geo_ore, _, geo_obs) = bp
    best = 0
    max_ore = max(ore_ore, clay_ore, obs_ore, geo_ore)

    @lru_cache(maxsize=None)
    def dfs(t, ore, clay, obs, geo, ro, rc, rob, rg):
        nonlocal best
        if geo + rg * t + t * (t - 1) // 2 <= best:
            return 0
        if t == 0:
            return geo
        res = geo + rg * t
        # cap stock so the cache stays small
        o_cap = max_ore * t
        c_cap = obs_clay * t
        b_cap = geo_obs * t
        for kind in range(4):
            need = [(ore_ore, 0, 0), (clay_ore, 0, 0), (obs_ore, obs_clay, 0), (geo_ore, 0, geo_obs)][kind]
            wait = 0
            ok = True
            for have, rate, req in ((ore, ro, need[0]), (clay, rc, need[1]), (obs, rob, need[2])):
                if req > 0:
                    if rate == 0:
                        ok = False
                        break
                    if have < req:
                        wait = max(wait, -(-(req - have) // rate))
            if not ok:
                continue
            nt = t - wait - 1
            if nt < 0:
                continue
            no = min(ore + ro * (wait + 1) - need[0], o_cap)
            nc = min(clay + rc * (wait + 1) - need[1], c_cap)
            nb = min(obs + rob * (wait + 1) - need[2], b_cap)
            ng = geo + rg * (wait + 1)
            nro, nrc, nrob, nrg = ro, rc, rob, rg
            if kind == 0:
                if ro >= max_ore:
                    continue
                nro += 1
            elif kind == 1:
                if rc >= obs_clay:
                    continue
                nrc += 1
            elif kind == 2:
                if rob >= geo_obs:
                    continue
                nrob += 1
            else:
                nrg += 1
            res = max(res, dfs(nt, no, nc, nb, ng, nro, nrc, nrob, nrg))
        best = max(best, res)
        return res

    v = dfs(total_time, 0, 0, 0, 0, 1, 0, 0, 0)
    return max(v, best)


def main():
    bps = []
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        nums = [int(v) for v in re.findall(r"\d+", line)]
        bps.append(((nums[1], 0, 0), (nums[2], 0, 0), (nums[3], nums[4], 0), (nums[5], 0, nums[6])))
    p1 = 0
    for i, bp in enumerate(bps):
        p1 += (i + 1) * geodes(bp, 24)
    print("Part 1:", p1)
    p2 = 1
    for bp in bps[:3]:
        p2 *= geodes(bp, 32)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
