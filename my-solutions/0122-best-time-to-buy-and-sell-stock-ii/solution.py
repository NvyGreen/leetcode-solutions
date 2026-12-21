class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        valley, peak = prices[0], prices[0]
        i, n = 0, len(prices)

        while i < n - 1:
            while i < n - 1 and prices[i] >= prices[i + 1]:
                i += 1
            valley = prices[i]

            while i < n - 1 and prices[i] <= prices[i + 1]:
                i += 1
            peak = prices[i]

            profit += peak - valley
        
        return profit
