class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n <= 1:
            return 0
        profit = 0
        minbuy = prices[0]
        for i in range(1, n):
            currPrice = prices[i]
            currProfit = currPrice - minbuy
            if currPrice < minbuy:
                minbuy = currPrice
            profit = max(currProfit, profit)
        return profit
