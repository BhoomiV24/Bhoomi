from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        total_cost = C[n]
        INF = 10**30
        dp = [INF] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            best = INF
            suffix_k = k * (total_cost - C[i])
            for j in range(i + 1, n + 1):
                val = P[j] * (C[j] - C[i]) + suffix_k + dp[j]
                if val < best:
                    best = val
            dp[i] = best

        return dp[0]