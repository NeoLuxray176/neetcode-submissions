class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        HOLD = 0
        FREE = 1

        dp = [[0, 0] for _ in range(n + 2)]

        for i in range(n - 1, -1, -1):
            # We currently own no coin
            buy = dp[i + 1][HOLD] - prices[i]
            hold = dp[i + 1][FREE]
            dp[i][FREE] = max(buy, hold)

            # We are currently holding a coin
            sell  = dp[i + 2][FREE] + prices[i]
            hold = dp[i + 1][HOLD]
            dp[i][HOLD] = max(sell, hold)

        return dp[0][FREE]
