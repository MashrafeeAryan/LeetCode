class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        """
        top index = len(cost)
        dp[0]
        """ 
        dp = [0] * len(cost)
        dp[0]=cost[0]
        dp[1] = cost[1]
        # dp of 1 and 0 is 0 because we start there
        # dp contians the minimum cost to reach ith index

        for i in range(2, len(cost)):
            dp[i] = min(dp[i-1]+cost[i], dp[i-2]+cost[i])
        
        return min(dp[-1], dp[-2])