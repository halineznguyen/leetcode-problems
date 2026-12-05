class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cheapest = prices[0]
        best = 0
        for price in prices:
            cheapest = min(cheapest, price)
            best = max(best, price - cheapest)
        return best