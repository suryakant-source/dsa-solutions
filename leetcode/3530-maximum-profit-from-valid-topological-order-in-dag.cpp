// 3530. Maximum Profit from Valid Topological Order in DAG
// Difficulty: Hard
// Topic: Bitmask Dynamic Programming, Graph Theory
// Approach: dp[mask] = best profit after placing exactly the nodes in mask (positions
//           1..popcount(mask)). For each reachable mask try every node whose in-edges all
//           sit inside the mask, place it next and add score[v] * (popcount + 1).
//           Written in C++ because the worst case (n = 22, ~2^22 * 22 transitions) takes
//           ~10 s in CPython and ~0.2 s here.
// Complexity: O(2^n * n) time, O(2^n) space.
// Solved: 2026-12-29 (daily challenge)
class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        vector<int> pre(n, 0);
        for (auto &e : edges) pre[e[1]] |= 1 << e[0];
        int size = 1 << n;
        vector<long long> dp(size, -1);
        dp[0] = 0;
        vector<int> pc(size, 0);
        for (int m = 1; m < size; ++m) pc[m] = pc[m >> 1] + (m & 1);
        for (int mask = 0; mask < size; ++mask) {
            long long cur = dp[mask];
            if (cur < 0) continue;
            int k = pc[mask] + 1;
            int rem = (~mask) & (size - 1);
            for (int v = 0; v < n; ++v) {
                int bit = 1 << v;
                if (!(rem & bit)) continue;
                if (pre[v] & ~mask) continue;
                int nm = mask | bit;
                long long val = cur + (long long)score[v] * k;
                if (val > dp[nm]) dp[nm] = val;
            }
        }
        return (int)dp[size - 1];
    }
};
