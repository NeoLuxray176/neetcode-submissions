class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        profit = 0
        curr = prices[0]

        for price in prices:
            if price > curr:
                profit = max(profit, price - curr)
            else: # price is smaller; can buy stock for cheaper than in the past
                curr = price

        return profit
        