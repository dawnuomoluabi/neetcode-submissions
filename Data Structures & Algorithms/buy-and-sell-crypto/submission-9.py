class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # max profit
        # buy < sell

        profit = 0
        minbuy = prices[0]  # lowest price seen so far, giving us max profit
        for price in prices[1:]:
            minbuy = min(price, minbuy)
            profit = max(price - minbuy, profit)
        return profit
            