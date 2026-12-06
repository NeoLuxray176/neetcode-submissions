class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)

        res = [amount + 1] * (amount + 1)
        res[0] = 0

        for i in range(amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    res[i] = min(res[i - coin] + 1, res[i])

        if res[-1] == amount + 1:
            return -1
        return res[-1]