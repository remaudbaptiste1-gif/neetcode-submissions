from functools import cache

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        @cache
        def dfs(k):
            if k ==0 :
                return cost[0]
            if k ==1:
                return cost[1]

            return cost[k] + min(dfs(k-1), dfs(k-2))
        return min(dfs(n - 1), dfs(n - 2))
            

        