class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)

        res = [(amount + 1)] * (amount + 1)
        res[0] = 0

        for i in range(amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    res[i] = min(res[i], res[i - coin] + 1)

        # for coin in coins:
        #     for i in range(coin, amount + 1):
        #         res[i] = min(res[i], res[i - coin] + 1)

        if res[amount] == amount + 1:
            return -1

        return res[amount]